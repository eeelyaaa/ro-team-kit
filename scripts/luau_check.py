#!/usr/bin/env python3
"""Check Luau files on this machine, without Studio and without the `studio` lock.

Usage: python scripts/luau_check.py <file-or-folder>... [--globals A,B] [--quiet]
Example: python scripts/luau_check.py projects/<game>/src projects/<game>/studio

FAIL (exit 1):
  syntax    the file doesn't parse
  global    a name that is neither a local in scope nor a known global: a typo, or a helper used above
            its `local` line. loadstring and a compiler accept these; they are nil when the line runs.
  return    a ModuleScript under src/ whose last statement isn't `return`
WARN: a global assigned in the file (usually a missing `local`); a function near Luau's limit of 200 live locals (an
upper bound: constants take no register). `local X = X or default` (a value the caller injects) is accepted.

Syntax and scope come from the small parser below (standard library only). It doesn't check types, property names or
API use, and a new Luau feature may be reported as a syntax error: Studio's compile pass stays the authority. When
`luau-compile` (from the official Luau releases) is on PATH, or in .tools/ at the repo root, it judges syntax as well.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"node_modules", ".git", "Packages", "ServerPackages", "DevPackages"}
KNOWN = set("""
_G _VERSION assert error gcinfo getfenv getmetatable ipairs loadstring newproxy next pairs pcall print collectgarbage rawequal rawget
rawlen rawset require select setfenv setmetatable tonumber tostring type typeof unpack xpcall bit32 buffer coroutine
debug math os string table utf8 vector integer
DebuggerManager PluginManager delay elapsedTime settings spawn stats tick time UserSettings version wait warn Delay
ElapsedTime Spawn Stats Version Wait printidentity game Game workspace Workspace plugin script shared Enum task Axes
BrickColor CFrame Color3 ColorSequence ColorSequenceKeypoint Content DateTime DockWidgetPluginGuiInfo Faces
FloatCurveKey Font Instance NumberRange NumberSequence NumberSequenceKeypoint OverlapParams Path2DControlPoint
PathWaypoint PhysicalProperties Random Ray RaycastParams Rect Region3 Region3int16 RotationCurveKey Secret SharedTable
TweenInfo UDim UDim2 ValueCurveKey Vector2 Vector2int16 Vector3 Vector3int16 CatalogSearchParams SecurityCapabilities
""".split())
KEYWORDS = set("and break do else elseif end false for function if in local nil not or repeat return then true until while".split())
COMPOUND = {"+=", "-=", "*=", "/=", "//=", "%=", "^=", "..="}
BINARY = {"+", "-", "*", "/", "//", "%", "^", "..", "==", "~=", "<", "<=", ">", ">=", "and", "or"}
SPACE = re.compile(r"[ \t\r\n\f\v]+")
NAME = re.compile(r"[A-Za-z_]\w*")
NUMBER = re.compile(r"0[xX][0-9a-fA-F_]+|0[bB][01_]+|(?:\d[\d_]*\.?[\d_]*|\.\d[\d_]*)(?:[eE][+-]?[\d_]+)?")
LONG = re.compile(r"\[(=*)\[")
STRING = re.compile(r"\"(?:[^\"\\\n]|\\z\s*|\\\r?\n|\\.)*\"|'(?:[^'\\\n]|\\z\s*|\\\r?\n|\\.)*'")
OP = re.compile(r"\.\.\.|\.\.=|//=|\.\.|//|::|->|[=~<>]=|[-+*/%^]=|[-+*/%^#<>=(){}\[\];:,.?|&@]")


class Bad(Exception):
    def __init__(self, line, text):
        super().__init__(text)
        self.line, self.text = line, text


def lex(s, i=0, line=1, inside=False):
    """Tokens (kind, value, line). `inside` lexes one {expression} of an interpolated string, up to its brace."""
    out, depth, n = [], 0, len(s)
    while i < n:
        m = SPACE.match(s, i)
        if m:
            line += m.group().count("\n")
            i = m.end()
            continue
        c = s[i]
        if s.startswith("--", i) or LONG.match(s, i):
            comment = c == "-"
            m = LONG.match(s, i + 2 if comment else i)
            if m:
                close = "]" + m.group(1) + "]"
                j = s.find(close, m.end())
                if j < 0:
                    raise Bad(line, "unfinished long " + ("comment" if comment else "string"))
                if not comment:
                    out.append(("string", "", line))
                line += s.count("\n", i, j)
                i = j + len(close)
            else:
                j = s.find("\n", i)
                i = n if j < 0 else j
            continue
        m = NAME.match(s, i)
        if m:
            out.append(("key" if m.group() in KEYWORDS else "name", m.group(), line))
            i = m.end()
            continue
        if c.isdigit() or (c == "." and s[i + 1:i + 2].isdigit()):
            m = NUMBER.match(s, i)
            i = m.end()
            if NAME.match(s, i):
                raise Bad(line, "malformed number near '%s'" % s[m.start():i + 1])
            out.append(("number", m.group(), line))
            continue
        if c in "\"'":
            m = STRING.match(s, i)
            if not m:
                raise Bad(line, "unfinished string")
            out.append(("string", m.group(), line))
            line += m.group().count("\n")
            i = m.end()
            continue
        if c == "`":
            parts, start = [], line
            i += 1
            while True:
                if i >= n or s[i] == "\n":
                    raise Bad(start, "unfinished interpolated string")
                if s[i] == "\\":
                    line += s[i + 1:i + 2] == "\n"
                    i += 2
                elif s[i] == "`":
                    i += 1
                    break
                elif s[i] == "{":
                    toks, i, line = lex(s, i + 1, line, True)
                    parts.append(toks)
                else:
                    i += 1
            out.append(("interp", parts, start))
            continue
        m = OP.match(s, i)
        if not m:
            raise Bad(line, "unexpected character '%s'" % c)
        v = m.group()
        if inside and v in "{}":
            if v == "}" and depth == 0:
                return out + [("eof", "}", line)], i + 1, line
            depth += 1 if v == "{" else -1
        out.append(("op", v, line))
        i = m.end()
    if inside:
        raise Bad(line, "unfinished {expression} in an interpolated string")
    return out + [("eof", "<eof>", line)], i, line


class Parser:
    def __init__(self, tokens):
        self.t, self.i = tokens, 0
        self.scopes = [{}]
        self.live = [0]                 # locals alive, per function being parsed
        self.uses, self.sets = [], {}   # global reads (name, line, scopes at that point); global writes
        self.crowded = None
        self.returns = False

    # tokens
    @property
    def v(self):
        k, v, _ = self.t[self.i]
        return v if k in ("key", "op", "name") else None

    @property
    def kind(self):
        return self.t[self.i][0]

    @property
    def line(self):
        return self.t[self.i][2]

    def peek(self, n=1):
        return self.t[min(self.i + n, len(self.t) - 1)]

    def isop(self, *vals):
        return self.kind in ("key", "op") and self.v in vals

    def take(self, *vals):
        if self.isop(*vals):
            self.i += 1
            return True
        return False

    def shown(self):
        k, v, _ = self.t[self.i]
        return "a string" if k in ("string", "interp") else "'%s'" % v

    def need(self, val, opened=None):
        if not self.take(val):
            where = " (to close '%s' at line %d)" % opened if opened else ""
            raise Bad(self.line, "expected '%s'%s, got %s" % (val, where, self.shown()))

    def name(self):
        if self.kind != "name":
            raise Bad(self.line, "expected a name, got " + self.shown())
        self.i += 1
        return self.t[self.i - 1][1]

    # scopes
    def push(self):
        self.scopes.append({})

    def pop(self):
        self.live[-1] -= len(self.scopes.pop())

    def declare(self, name, line=None):
        if name not in self.scopes[-1]:
            self.live[-1] += 1
            if self.live[-1] > 200 and not self.crowded:
                self.crowded = line or self.line
        self.scopes[-1][name] = line or self.line

    def read(self, name, line):
        if not any(name in s for s in self.scopes):
            self.uses.append((name, line, list(self.scopes)))

    # statements
    def chunk(self):
        self.returns = self.block()
        if self.kind != "eof":
            raise Bad(self.line, "expected the end of the file, got " + self.shown())

    def block(self):
        """Statements up to a closing keyword. True when the last one is a return."""
        while True:
            if self.kind == "eof" or self.isop("end", "else", "elseif", "until"):
                return False
            word, line = self.v, self.line
            final = self.statement()
            self.take(";")
            if final:
                if not (self.kind == "eof" or self.isop("end", "else", "elseif", "until")):
                    raise Bad(self.line, "'%s' at line %d must be the last statement of its block" % (word, line))
                return word == "return"

    def body(self, word, line, close="end"):
        self.push()
        self.block()
        self.pop()
        if close:
            self.need(close, (word, line))

    def statement(self):
        line = self.line
        while self.take("@"):
            if self.take("["):
                while not self.take("]"):
                    if self.kind == "eof":
                        raise Bad(line, "unfinished attribute")
                    self.i += 1
            else:
                self.name()
        if self.take("if"):
            self.expr()
            self.need("then")
            self.body("if", line, None)
            while self.take("elseif"):
                self.expr()
                self.need("then")
                self.body("if", line, None)
            if self.take("else"):
                self.body("if", line, None)
            self.need("end", ("if", line))
        elif self.take("while"):
            self.expr()
            self.need("do")
            self.body("while", line)
        elif self.take("do"):
            self.body("do", line)
        elif self.take("repeat"):
            self.push()
            self.block()
            self.need("until", ("repeat", line))
            self.expr()
            self.pop()
        elif self.take("for"):
            names = self.bindings()
            if self.take("="):
                if len(names) != 1:
                    raise Bad(line, "a numeric for takes one name")
                self.expr()
                self.need(",")
                self.expr()
                if self.take(","):
                    self.expr()
            else:
                self.need("in")
                self.exprs()
            self.need("do")
            self.push()
            for n, at in names:
                self.declare(n, at)
            self.block()
            self.pop()
            self.need("end", ("for", line))
        elif self.take("function"):
            n, at = self.name(), line
            method = False
            if self.isop(".", ":"):
                self.read(n, at)
                while self.take("."):
                    self.name()
                if self.take(":"):
                    self.name()
                    method = True
            elif not any(n in s for s in self.scopes):
                self.sets.setdefault(n, at)
            self.function(line, method)
        elif self.take("local"):
            if self.take("function"):
                self.declare(self.name(), line)
                self.function(line)
            else:
                names = self.bindings()
                if self.take("="):
                    self.exprs()
                for n, at in names:
                    self.declare(n, at)
        elif self.take("return"):
            if not (self.kind == "eof" or self.isop("end", "else", "elseif", "until", ";")):
                self.exprs()
            return True
        elif self.take("break"):
            return True
        elif self.take(";"):
            raise Bad(line, "unexpected ';'")
        elif self.kind == "name" and self.v == "export" and self.peek()[1] == "type":
            self.i += 1
            self.alias()
        elif self.kind == "name" and self.v == "type" and (self.peek()[0] == "name" or self.peek()[1] == "function"):
            self.alias()
        elif self.kind == "name" and self.v == "continue" and not self.follows_name():
            self.i += 1
            return True
        else:
            self.assignment()
        return False

    def follows_name(self):
        k, v, _ = self.peek()
        return k in ("string", "interp") or (k == "op" and (v in "=.:[(,{" or v in COMPOUND))

    def assignment(self):
        targets = []
        while True:
            at = self.i
            kind = self.suffixed(target=True)
            targets.append((self.t[at], kind))
            if not self.take(","):
                break
        ok = all(k in ("name", "index") for _, k in targets)
        compound = self.kind == "op" and self.v in COMPOUND
        if self.isop("=") or (compound and len(targets) == 1):
            if not ok:
                raise Bad(self.line, "can't assign to this expression")
            self.i += 1
            for tok, k in targets:
                if k == "name" and not any(tok[1] in s for s in self.scopes):
                    if compound:
                        self.read(tok[1], tok[2])
                    self.sets.setdefault(tok[1], tok[2])
            self.exprs()
        elif len(targets) > 1 or targets[0][1] != "call":
            raise Bad(targets[0][0][2], "incomplete statement: expected an assignment or a call, got " + self.shown())

    def bindings(self):
        out = []
        while True:
            at = self.line
            out.append((self.name(), at))
            if self.isop("<") and self.peek()[0] == "name" and self.peek(2)[1] == ">":
                self.i += 3
            if self.take(":"):
                self.type()
            if not self.take(","):
                return out

    def function(self, line, method=False):
        self.generics()
        self.need("(")
        self.live.append(0)
        self.push()
        if method:
            self.declare("self")
        while not self.isop(")"):
            if self.take("..."):
                if self.take(":"):
                    self.type()
                break
            at = self.line
            self.declare(self.name(), at)
            if self.take(":"):
                self.type()
            if not self.take(","):
                break
            if self.isop(")"):
                raise Bad(self.line, "expected a parameter after ','")
        self.need(")")
        if self.take(":"):
            self.type()
        self.block()
        self.pop()
        self.live.pop()
        self.need("end", ("function", line))

    # expressions
    def exprs(self):
        self.expr()
        while self.take(","):
            self.expr()

    def expr(self):
        while True:
            while self.take("not", "-", "#"):
                pass
            self.simple()
            while self.take("::"):
                self.type()
            if not (self.kind in ("op", "key") and self.v in BINARY):
                return
            self.i += 1

    def simple(self):
        line = self.line
        if self.kind in ("number", "string"):
            self.i += 1
        elif self.kind == "interp":
            self.interp()
        elif self.take("nil", "true", "false", "..."):
            pass
        elif self.isop("{"):
            self.table()
        elif self.isop("@"):
            while self.take("@"):
                self.name()
            self.need("function")
            self.function(line)
        elif self.take("function"):
            self.function(line)
        elif self.take("if"):
            self.expr()
            self.need("then")
            self.expr()
            while self.take("elseif"):
                self.expr()
                self.need("then")
                self.expr()
            self.need("else", ("if", line))
            self.expr()
        else:
            self.suffixed()

    def interp(self):
        for tokens in self.t[self.i][1]:
            outer = (self.t, self.i)
            self.t, self.i = tokens, 0
            self.expr()
            if self.kind != "eof":
                raise Bad(self.line, "expected '}' in an interpolated string, got " + self.shown())
            self.t, self.i = outer
        self.i += 1

    def suffixed(self, target=False):
        line = self.line
        if self.take("("):
            self.expr()
            self.need(")", ("(", line))
            kind = "group"
        elif self.kind == "name":
            n = self.name()
            kind = "name"
            if not (target and (self.isop("=", ",") or (self.kind == "op" and self.v in COMPOUND))):
                self.read(n, line)
        else:
            raise Bad(line, "unexpected " + self.shown())
        while True:
            if self.take("."):
                self.name()
                kind = "index"
            elif self.isop("["):
                at = self.line
                self.i += 1
                self.expr()
                self.need("]", ("[", at))
                kind = "index"
            elif self.take(":"):
                self.name()
                self.instantiation()
                self.arguments()
                kind = "call"
            elif self.isop("("):
                if self.line != self.t[self.i - 1][2]:
                    raise Bad(self.line, "ambiguous: '(' on a new line reads as a call of the line above; add ';' there")
                self.arguments()
                kind = "call"
            elif self.isop("{") or self.kind in ("string", "interp"):
                self.arguments()
                kind = "call"
            elif not self.instantiation():
                return kind

    def instantiation(self):
        """f<<T>>(): explicit type arguments."""
        if not (self.isop("<") and self.peek()[1] == "<" and self.peek()[0] == "op"):
            return False
        self.i += 1
        self.type_args()
        self.need(">")
        return True

    def arguments(self):
        line = self.line
        if self.kind == "string":
            self.i += 1
        elif self.kind == "interp":
            self.interp()
        elif self.isop("{"):
            self.table()
        else:
            self.need("(")
            if not self.isop(")"):
                self.exprs()
            self.need(")", ("(", line))

    def table(self):
        line = self.line
        self.need("{")
        while not self.isop("}"):
            if self.take("["):
                self.expr()
                self.need("]")
                self.need("=")
                self.expr()
            elif self.kind == "name" and self.peek()[:2] == ("op", "="):
                self.i += 2
                self.expr()
            else:
                self.expr()
            if not self.take(",", ";"):
                break
        self.need("}", ("{", line))

    # types (their names aren't checked)
    def generics(self):
        if self.take("<"):
            while not self.isop(">"):
                self.name()
                self.take("...")
                if self.take("="):
                    self.type()
                if not self.take(","):
                    break
            self.need(">")

    def alias(self):
        self.i += 1
        if self.isop("function"):
            line = self.line
            self.i += 1
            self.name()
            keep = self.uses
            self.uses = []              # runs in the type environment, where `types` exists
            self.function(line)
            self.uses = keep
            return
        self.name()
        self.generics()
        self.need("=")
        self.type()

    def type_args(self):
        self.need("<")
        while not self.isop(">"):
            self.type()
            if not self.take(","):
                break
        self.need(">")

    def type(self):
        self.take("|", "&")
        while True:
            self.simple_type()
            while self.take("?"):
                pass
            if not self.take("|", "&"):
                return

    def simple_type(self):
        line = self.line
        if self.kind == "string" or self.isop("nil", "true", "false"):
            self.i += 1
        elif self.take("..."):
            self.type()
        elif self.isop("{"):
            self.i += 1
            while not self.isop("}"):
                if self.kind == "name" and self.v in ("read", "write") and (self.peek()[0] == "name" or self.peek()[1] == "["):
                    self.i += 1
                if self.take("["):
                    self.type()
                    self.need("]")
                    self.need(":")
                elif self.kind == "name" and self.peek()[:2] == ("op", ":"):
                    self.i += 2
                self.type()
                if not self.take(",", ";"):
                    break
            self.need("}", ("{", line))
        elif self.isop("(", "<"):
            self.generics()
            self.need("(")
            while not self.isop(")"):
                if self.kind == "name" and self.peek()[:2] == ("op", ":"):
                    self.i += 2
                self.type()
                if not self.take(","):
                    break
            self.need(")", ("(", line))
            if self.take("->"):
                self.type()
        elif self.kind == "name":
            word = self.name()
            if word == "typeof" and self.take("("):
                self.expr()
                self.need(")")
                return
            while self.take("."):
                self.name()
            if self.isop("<"):
                self.type_args()
            self.take("...")
        else:
            raise Bad(line, "expected a type, got " + self.shown())


def check(path, extra=frozenset()):
    """(fails, warns) for one file; each entry is (line, kind, text)."""
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    if text.startswith("#!"):
        text = "--" + text
    try:
        p = Parser(lex(text)[0])
        p.chunk()
    except Bad as e:
        return [(e.line, "syntax", e.text)], []
    fails, seen = [], set()
    for name, line, scopes in p.uses:
        if name in KNOWN or name in extra or name in p.sets or name in seen:
            continue
        seen.add(name)
        later = [s[name] for s in scopes if name in s]
        if line in later:
            continue
        fails.append((line, "global", "'%s' is used above its `local` at line %d, so it is nil here" % (name, later[-1])
                      if later else "'%s' is not defined (typo, or a local out of scope)" % name))
    module = "src" in path.resolve().parts and not re.search(r"\.(server|client|plugin)\.luau?$", path.name)
    if module and not p.returns:
        fails.append((p.line, "return", "a ModuleScript must end with `return`"))
    warns = [(at, "global", "assigns the global '%s' (missing `local`?)" % n) for n, at in p.sets.items() if n not in KNOWN]
    if p.crowded:
        warns.append((p.crowded, "locals", "about 200 locals alive in one function (Studio refuses more)"))
    return fails, warns


def compiler():
    for folder in (None, str(ROOT / ".tools")):
        found = shutil.which("luau-compile", path=folder)
        if found:
            return found
    return None


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    paths, extra, quiet = [], set(), False
    args = iter(argv)
    for a in args:
        if a == "--globals":
            extra |= set(next(args, "").split(","))
        elif a == "--quiet":
            quiet = True
        elif a.startswith("-"):
            print(__doc__)
            return 0 if a in ("-h", "--help") else 2
        else:
            paths.append(Path(a))
    files = []
    for p in paths:
        if p.is_dir():
            files += sorted(f for f in p.rglob("*.lua*") if f.suffix in (".lua", ".luau") and not SKIP & set(f.parts))
        elif p.is_file():
            files.append(p)
        else:
            print("no such file or folder: %s" % p)
            return 2
    if not files:
        print(__doc__ if not paths else "no .lua or .luau files found")
        return 2
    real, bad, warned = compiler(), 0, 0
    for f in files:
        fails, warns = check(f, extra)
        if real:
            run = subprocess.run([real, "--null", str(f)], capture_output=True, text=True, encoding="utf-8", errors="replace")
            fails = [x for x in fails if x[1] != "syntax"]     # the real compiler overrules the parser on syntax
            if run.returncode:
                fails.insert(0, (0, "syntax", (run.stderr or run.stdout).strip()[:400]))
        for line, kind, text in sorted(fails):
            print("FAIL %s %s:%d: %s" % (kind, f.as_posix(), line, text))
        if not quiet:
            for line, kind, text in warns:
                print("WARN %s %s:%d: %s" % (kind, f.as_posix(), line, text))
        bad += bool(fails)
        warned += len(warns)
    print("%d files: %d ok, %d with failures, %d warnings. Syntax by %s; types and API use not checked."
          % (len(files), len(files) - bad, bad, warned, "luau-compile" if real else "the built-in parser"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
