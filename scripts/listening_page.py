#!/usr/bin/env python3
"""Build a listening page so the manager can hear sound candidates and pick one per slot.

Agents can't hear. This turns a folder of candidates into one HTML page with a player per candidate, the
measurements an agent took, and a pick button per slot. The picks are shown as text to paste back into the chat.

Folder layout (one sub-folder per slot; names sort in listening order):

    candidates/
      01 ButtonClick/
        candidates.json        optional, see below
        a.ogg  b.ogg  c.wav    local files (earshot renders, Higgsfield downloads)
      02 MenuMusic/
        candidates.json        store ids need no file

candidates.json (all fields optional except one of "file" or "id" per candidate):

    {"event": "the shop opens", "feel": "bright, 1 to 2 s", "question": "too long?",
     "candidates": [
       {"label": "A", "file": "a.ogg", "source": "earshot success/rise", "length": "0.7 s", "notes": "peak at 0.1 s"},
       {"label": "B", "id": 17208361335, "source": "Roblox GUI - Notification High (Roblox)", "length": "~2 s"}]}

A slot folder without candidates.json lists its audio files as A, B, C. Slot-level "listen_only": true shows the candidates with no pick button (for sounds already in the game that
the manager only needs to hear and judge: put the asset id in "source"; nothing from that slot is in the picks box).
A store id can't be played from a file:
the page links to its Creator Store listing, which has a play button.

Usage:  python scripts/listening_page.py <candidates folder> [--title "Game: sounds to pick"]
Writes: <candidates folder>/index.html (open it in a browser). Standard library only.
"""
import argparse
import html
import json
import sys
from pathlib import Path
from urllib.parse import quote

AUDIO = {".ogg", ".mp3", ".wav", ".flac", ".m4a", ".webm"}

CSS = """
:root{--bg:#f6f5f2;--card:#fff;--ink:#1c1b19;--dim:#6b675f;--line:#dedad2;--pick:#1f7a4d;--pickbg:#e3f3ea}
@media (prefers-color-scheme:dark){:root{--bg:#161614;--card:#201f1c;--ink:#eceae4;--dim:#a09b90;--line:#35332e;--pick:#5fd19a;--pickbg:#173326}}
*{box-sizing:border-box}body{margin:0;padding:24px 16px 120px;background:var(--bg);color:var(--ink);font:16px/1.45 system-ui,sans-serif}
main{max-width:860px;margin:0 auto}h1{font-size:24px;margin:0 0 4px}p.lead{color:var(--dim);margin:0 0 24px}
section{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;margin:0 0 16px}
h2{font-size:18px;margin:0 0 2px}.meta{color:var(--dim);font-size:14px;margin:0 0 12px}.q{font-weight:600;margin:0 0 12px}
.cand,.lcand{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;align-items:center;padding:10px;border:1px solid var(--line);border-radius:10px;margin:0 0 8px}
.lcand .lbl{grid-row:span 2;min-width:52px;min-height:52px;display:flex;align-items:center;justify-content:center;font:600 13px ui-monospace,monospace;color:var(--dim)}
.cand.picked{border-color:var(--pick);background:var(--pickbg)}
.cand button{grid-row:span 2;min-width:52px;min-height:52px;font:600 18px system-ui;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);cursor:pointer}
.cand.picked button{background:var(--pick);color:#fff;border-color:var(--pick)}
.src{font-size:14px}.nums{font-size:13px;color:var(--dim)}audio{width:100%;height:36px;grid-column:2}
a{color:inherit}.none{font-size:14px;color:var(--dim);margin:4px 0 0}
#bar{position:fixed;left:0;right:0;bottom:0;background:var(--card);border-top:1px solid var(--line);padding:10px 16px}
#bar div{max-width:860px;margin:0 auto;display:flex;gap:12px;align-items:center}
#picks{flex:1;min-height:44px;resize:vertical;font:13px ui-monospace,monospace;background:var(--bg);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:6px}
#copy{min-height:44px;padding:0 16px;border-radius:8px;border:0;background:var(--pick);color:#fff;font:600 15px system-ui;cursor:pointer}
"""

JS = """
const picks={};const key='picks:'+location.pathname;
try{Object.assign(picks,JSON.parse(localStorage.getItem(key)||'{}'))}catch(e){}
function show(){document.querySelectorAll('.cand').forEach(c=>c.classList.toggle('picked',picks[c.dataset.slot]===c.dataset.label));
 const slots=[...new Set([...document.querySelectorAll('.cand')].map(c=>c.dataset.slot))];
 document.getElementById('picks').value=slots.map(s=>s+': '+(picks[s]||'(no pick)')).join('\\n');
 try{localStorage.setItem(key,JSON.stringify(picks))}catch(e){}}
document.addEventListener('click',e=>{const b=e.target.closest('.cand button');if(!b)return;const c=b.parentElement;
 picks[c.dataset.slot]=picks[c.dataset.slot]===c.dataset.label?undefined:c.dataset.label;show()});
document.addEventListener('play',e=>{document.querySelectorAll('audio').forEach(a=>{if(a!==e.target)a.pause()})},true);
document.getElementById('copy').onclick=()=>{const t=document.getElementById('picks');t.select();
 (navigator.clipboard?navigator.clipboard.writeText(t.value):Promise.reject()).catch(()=>document.execCommand('copy'));
 document.getElementById('copy').textContent='Copied'};
show();
"""


def load_slot(folder):
    spec = {}
    meta = folder / "candidates.json"
    if meta.exists():
        try:
            spec = json.loads(meta.read_text(encoding="utf-8"))
        except json.JSONDecodeError as err:
            sys.exit("%s: not valid JSON (%s)" % (meta, err))
    cands = spec.get("candidates")
    if not cands:
        files = sorted(p for p in folder.iterdir() if p.suffix.lower() in AUDIO)
        cands = [{"label": chr(65 + i), "file": p.name} for i, p in enumerate(files)]
    for i, c in enumerate(cands):
        c.setdefault("label", chr(65 + i))
        if "file" in c and not (folder / c["file"]).exists():
            sys.exit("%s: candidate %s names a file that is not there: %s" % (folder.name, c["label"], c["file"]))
        if "file" not in c and "id" not in c:
            sys.exit("%s: candidate %s has neither a file nor an id" % (folder.name, c["label"]))
    return spec, cands


def render(root, title):
    slots = sorted(p for p in root.iterdir() if p.is_dir())
    if not slots:
        sys.exit("%s has no slot folders (one sub-folder per sound to pick)" % root)
    esc = html.escape
    parts = []
    count = 0
    for folder in slots:
        spec, cands = load_slot(folder)
        if not cands:
            continue
        slot = folder.name
        out = ["<section><h2>%s</h2>" % esc(slot)]
        meta = " &middot; ".join(esc(str(spec[k])) for k in ("event", "feel") if spec.get(k))
        if meta:
            out.append('<p class="meta">%s</p>' % meta)
        if spec.get("question"):
            out.append('<p class="q">%s</p>' % esc(str(spec["question"])))
        for c in cands:
            count += 1
            label = str(c["label"])
            nums = " &middot; ".join(
                "%s %s" % (k, esc(str(c[k]))) for k in ("length", "loudness", "peak", "lead_silence", "tail", "licence") if c.get(k)
            )
            if c.get("notes"):
                nums = (nums + " &middot; " if nums else "") + esc(str(c["notes"]))
            src = esc(str(c.get("source") or c.get("file") or c.get("id")))
            if spec.get("listen_only"):
                out.append('<div class="lcand"><div class="lbl">%s</div>' % esc(label))
            else:
                out.append('<div class="cand" data-slot="%s" data-label="%s"><button type="button" aria-label="Pick %s">%s</button>'
                           % (esc(slot, quote=True), esc(label, quote=True), esc(label, quote=True), esc(label)))
            out.append('<div><div class="src">%s</div><div class="nums">%s</div></div>' % (src, nums))
            if "file" in c:
                out.append('<audio controls preload="none" src="%s"></audio>' % esc(quote(folder.name + "/" + c["file"]), quote=True))
            else:
                url = "https://create.roblox.com/store/asset/%d" % int(c["id"])
                out.append('<p class="none" style="grid-column:2">Store id %d: <a href="%s" target="_blank" rel="noopener">open the listing and press play</a>. '
                           '</p>' % (int(c["id"]), url))
            out.append("</div>")
        out.append("</section>")
        parts.append("".join(out))
    page = ("<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>"
            "<title>%s</title><style>%s</style><main><h1>%s</h1>"
            "<p class=lead>%d candidates in %d slots. Play each, press its letter to pick, then copy the picks and paste them into the chat. "
            "The numbers were measured by an agent that can't hear: your ear decides.</p>%s</main>"
            "<div id=bar><div><textarea id=picks readonly rows=2 aria-label='Your picks'></textarea><button id=copy type=button>Copy picks</button></div></div>"
            "<script>%s</script></html>") % (esc(title), CSS, esc(title), count, len(parts), "".join(parts), JS)
    out_file = root / "index.html"
    out_file.write_text(page, encoding="utf-8")
    return out_file, count, len(parts)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("folder", help="the candidates folder (one sub-folder per slot)")
    ap.add_argument("--title", default=None)
    args = ap.parse_args()
    root = Path(args.folder)
    if not root.is_dir():
        sys.exit("%s is not a folder" % root)
    out_file, count, slots = render(root, args.title or "Sounds to pick")
    print("Wrote %s (%d candidates in %d slots)" % (out_file, count, slots))


if __name__ == "__main__":
    main()
