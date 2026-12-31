#!/usr/bin/env bash
# Team-wide FIFO queue + lease lock for single-user resources.
#
# Resources:
#   computer  screen control, in AI apps that have it
#   studio    the Roblox Studio MCP (running code, play mode, console, screenshots)
#
# Usage:
#   scripts/lock.sh acquire <resource> --agent NAME --purpose "text" [--lease MIN=20] [--wait SEC=540]
#   scripts/lock.sh renew   <resource> --agent NAME [--lease MIN=20]
#   scripts/lock.sh release <resource> --agent NAME
#   scripts/lock.sh release <resource> --force          (manager: break a stuck lock)
#   scripts/lock.sh status  [resource]
#
# Exit codes: 0 ok | 75 still queued (wait timed out, your place in line is kept: call again)
#             1 error, or you are not the holder | 2 usage
#
# How it works: agents take a ticket and are served in order (first come, first served).
# The holder has a lease (default 20 min); renew it during long checks. An expired lease or a
# ticket nobody has refreshed for 15 min is cleaned up by the next caller, so a crashed agent
# can't block the line forever. If the resource is free and the ticket at the front hasn't been
# refreshed for 5 min, that ticket is dropped so the resource doesn't sit idle. NAME identifies one
# task, so parallel agents with the same role must use different names (scripter-shop, scripter-save).
# State lives in <repo>/.locks/ (gitignored).
#
# Test/tuning env vars: RO_LOCK_POLL (sec, default 5), RO_LOCK_LEASE_SEC (overrides --lease),
# RO_LOCK_TICKET_STALE_SEC (default 900), RO_LOCK_HEAD_STALE_SEC (default 300).
set -eu

root="$(cd "$(dirname "$0")/.." && pwd)"
base="$root/.locks"
poll="${RO_LOCK_POLL:-5}"
ticket_stale="${RO_LOCK_TICKET_STALE_SEC:-900}"
head_stale="${RO_LOCK_HEAD_STALE_SEC:-300}"

usage() { sed -n '2,26p' "$0" | sed 's/^# \{0,1\}//' >&2; exit 2; }
now() { date +%s; }
log() { mkdir -p "$base"; printf '%s %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*" >> "$base/log.txt"; }
read_field() { { sed -n "s/^$2=//p" "$1" 2>/dev/null || true; } | head -1; }

cmd="${1:-help}"
[ $# -gt 0 ] && shift
resource=""
if [ $# -gt 0 ] && [[ "$1" != --* ]]; then resource="$1"; shift; fi
agent=""; purpose="unspecified"; lease_min=20; wait_sec=540; force=0
while [ $# -gt 0 ]; do
  case "$1" in
    --agent)   [ $# -ge 2 ] || usage; agent="$2"; shift 2 ;;
    --purpose) [ $# -ge 2 ] || usage; purpose="$2"; shift 2 ;;
    --lease)   [ $# -ge 2 ] || usage; lease_min="$2"; shift 2 ;;
    --wait)    [ $# -ge 2 ] || usage; wait_sec="$2"; shift 2 ;;
    --force)   force=1; shift ;;
    *) usage ;;
  esac
done
lease_sec="${RO_LOCK_LEASE_SEC:-$(( lease_min * 60 ))}"

case "$cmd" in help|-h|--help) usage ;; esac

if [ "$cmd" != "status" ] || [ -n "$resource" ]; then
  [[ "$resource" =~ ^[a-z0-9-]+$ ]] || { echo "ERROR: resource must be like 'computer' or 'studio'" >&2; usage; }
fi
if [ "$cmd" != "status" ] && ! { [ "$cmd" = "release" ] && [ "$force" = 1 ]; }; then
  [[ "$agent" =~ ^[A-Za-z0-9._-]+$ ]] && [[ "$agent" != *__* ]] || { echo "ERROR: --agent NAME is required (letters, digits, . _ -; no '__')" >&2; usage; }
fi

setup_paths() {
  rdir="$base/$1"; qdir="$rdir/queue"; ldir="$rdir/lock.d"; info="$ldir/info"
  mkdir -p "$qdir"
}

write_info() { # purpose acquired
  local n; n="$(now)"
  printf 'agent=%s\npurpose=%s\nacquired=%s\nexpires=%s\n' "$agent" "$1" "$2" "$(( n + lease_sec ))" > "$info"
}

my_ticket() {
  local t
  for t in "$qdir"/*__"$agent"; do
    if [ -e "$t" ]; then printf '%s\n' "$t"; return 0; fi
  done
  return 1
}

reap() {
  local t exp seen
  if [ -f "$info" ]; then
    exp="$(read_field "$info" expires)"
    if [ -n "$exp" ] && [ "$(now)" -gt "$exp" ]; then
      log "$resource: lease of $(read_field "$info" agent) expired; lock reaped"
      rm -f "$info"; rmdir "$ldir" 2>/dev/null || true
    fi
  elif [ -d "$ldir" ] && [ -n "$(find "$ldir" -maxdepth 0 -mmin +1 2>/dev/null)" ]; then
    log "$resource: lock dir without owner info; reaped"
    rmdir "$ldir" 2>/dev/null || true
  fi
  for t in "$qdir"/*; do
    [ -e "$t" ] || continue
    seen="$(read_field "$t" seen)"
    if [ -n "$seen" ] && [ $(( $(now) - seen )) -gt "$ticket_stale" ]; then
      log "$resource: stale ticket $(basename "$t") removed"
      rm -f "$t"
    fi
  done
  # A free resource shouldn't sit idle behind someone at the front who stopped checking in.
  while [ ! -d "$ldir" ]; do
    t="$(ls -1 "$qdir" 2>/dev/null | sort | head -1)"
    [ -n "$t" ] || break
    seen="$(read_field "$qdir/$t" seen)"
    if [ -n "$seen" ] && [ $(( $(now) - seen )) -gt "$head_stale" ]; then
      log "$resource: idle ticket $t at the front removed"
      rm -f "$qdir/$t"
    else
      break
    fi
  done
}

queue_report() { # ticket
  local pos=0 n found=0 h hp left
  for n in $(ls -1 "$qdir" 2>/dev/null | sort); do
    pos=$(( pos + 1 ))
    if [ "$qdir/$n" = "$1" ]; then found=1; break; fi
  done
  [ "$found" = 1 ] || pos="?"
  if [ -f "$info" ]; then
    h="$(read_field "$info" agent)"; hp="$(read_field "$info" purpose)"
    left=$(( $(read_field "$info" expires) - $(now) ))
    echo "QUEUED $resource position=$pos holder=$h purpose=\"$hp\" lease_left=${left}s. Your place in line is kept: do other non-$resource work, then call acquire again within 5 minutes."
  else
    echo "QUEUED $resource position=$pos (resource is free but someone is ahead of you). Call acquire again."
  fi
}

cmd_acquire() {
  setup_paths "$resource"
  local deadline ticket head n
  deadline=$(( $(now) + wait_sec ))
  if [ -f "$info" ] && [ "$(read_field "$info" agent)" = "$agent" ]; then
    write_info "$(read_field "$info" purpose)" "$(read_field "$info" acquired)"
    echo "ACQUIRED $resource (already held by $agent; lease renewed)"; return 0
  fi
  ticket="$(my_ticket || true)"
  [ -n "$ticket" ] || ticket="$qdir/$(date +%s)-$(printf '%05d' $(( RANDOM % 100000 )))__$agent"
  while :; do
    printf 'agent=%s\npurpose=%s\nseen=%s\n' "$agent" "$purpose" "$(now)" > "$ticket"
    reap
    head="$(ls -1 "$qdir" 2>/dev/null | sort | head -1)"
    if [ -n "$head" ] && [ "$qdir/$head" = "$ticket" ]; then
      if mkdir "$ldir" 2>/dev/null; then
        n="$(now)"; write_info "$purpose" "$n"
        rm -f "$ticket"
        log "$resource: acquired by $agent ($purpose)"
        echo "ACQUIRED $resource (lease $(( (lease_sec + 59) / 60 )) min). Release it when done: scripts/lock.sh release $resource --agent $agent"
        return 0
      fi
    fi
    if [ "$(now)" -ge "$deadline" ]; then queue_report "$ticket"; return 75; fi
    sleep "$poll"
  done
}

cmd_renew() {
  setup_paths "$resource"
  if [ -f "$info" ] && [ "$(read_field "$info" agent)" = "$agent" ]; then
    write_info "$(read_field "$info" purpose)" "$(read_field "$info" acquired)"
    echo "RENEWED $resource (lease $(( (lease_sec + 59) / 60 )) min)"; return 0
  fi
  echo "ERROR: $agent does not hold $resource (it may have expired). Acquire it again." >&2; return 1
}

cmd_release() {
  setup_paths "$resource"
  if [ "$force" = 1 ]; then
    rm -f "$info"; rmdir "$ldir" 2>/dev/null || true
    log "$resource: force-released by manager"; echo "FORCE-RELEASED $resource"; return 0
  fi
  if [ ! -d "$ldir" ]; then echo "RELEASED $resource (it was not held)"; return 0; fi
  if [ "$(read_field "$info" agent)" != "$agent" ]; then
    echo "ERROR: $resource is held by $(read_field "$info" agent), not $agent. Not releasing." >&2; return 1
  fi
  rm -f "$info"; rmdir "$ldir"
  log "$resource: released by $agent"
  echo "RELEASED $resource"
}

cmd_status() {
  local r list n t
  if [ -n "$resource" ]; then list="$resource"; else
    list="computer studio"
    for r in "$base"/*/; do
      [ -d "$r" ] || continue; r="$(basename "$r")"
      case " $list " in *" $r "*) ;; *) list="$list $r" ;; esac
    done
  fi
  for r in $list; do
    resource="$r"; setup_paths "$r"
    reap
    if [ -f "$info" ]; then
      echo "$r: HELD by $(read_field "$info" agent) for \"$(read_field "$info" purpose)\", lease left $(( $(read_field "$info" expires) - $(now) ))s"
    elif [ -d "$ldir" ]; then echo "$r: HELD (owner info missing)"
    else echo "$r: free"; fi
    for n in $(ls -1 "$qdir" 2>/dev/null | sort); do
      t="$qdir/$n"; echo "  queued: $(read_field "$t" agent) for \"$(read_field "$t" purpose)\""
    done
  done
}

case "$cmd" in
  acquire) cmd_acquire ;;
  renew)   cmd_renew ;;
  release) cmd_release ;;
  status)  cmd_status ;;
  *) usage ;;
esac
