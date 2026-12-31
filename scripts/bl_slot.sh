#!/usr/bin/env bash
# bl_slot.sh <command...>: runs a heavy command (Blender, bake) when one of SLOTS slots is free and memory allows.
# Optional: only useful when several agents render at once. Limits: BL_SLOTS jobs at a time (default 2; about one per 5 GB of
# memory) and only with BL_MINGB of memory free (default 2; not checked on a Mac). Run it in the background; it waits its turn.
# First come, first served: each waiter holds a ticket in .locks/blender/queue, touched while it waits (dead after 3 min).
# BL_PRIO=1 goes before the default 5 (only for what the orchestrator named urgent). Tests: BL_DIR=<folder>.
main() {
  local old SLOTS=${BL_SLOTS:-2} MINGB=${BL_MINGB:-2} D s i kb first
  D="${BL_DIR:-$(cd "$(dirname "$0")/.." && pwd)/.locks/blender}"; Q="$D/queue"; mkdir -p "$Q"
  got=""; beat=""; tick="$Q/${BL_PRIO:-5}-$(date +%s%N)-$$"; : > "$tick"
  trap '[ -n "$beat" ] && kill "$beat" 2>/dev/null; rm -f "$tick"; [ -n "$got" ] && rm -rf "$got"' EXIT; trap 'exit 130' INT TERM
  while [ -z "$got" ]; do
    touch "$tick"; find "$Q" -type f -mmin +3 -delete 2>/dev/null
    first=$(ls "$Q" 2>/dev/null | sort | head -1)
    if [ "$first" = "$(basename "$tick")" ]; then
      kb=$(awk '/MemFree/{print $2}' /proc/meminfo 2>/dev/null || true)
      if [ "${kb:-9999999}" -ge $((MINGB*1048576)) ]; then
        for i in $(seq 1 "$SLOTS"); do s="$D/$i"
          old=6 # a running job touches its slot every 2 min
          [ -d "$s" ] && [ -n "$(find "$s" -maxdepth 0 -mmin +$old 2>/dev/null)" ] && rm -rf "$s"
          if mkdir "$s" 2>/dev/null; then got="$s"; : > "$s/live"; break; fi
        done
      fi
    fi
    [ -z "$got" ] && sleep "${BL_WAIT:-6}"
  done
  rm -f "$tick"
  ( while sleep 120; do [ -d "$got" ] && touch "$got"; done ) >/dev/null 2>&1 & beat=$!
  echo "bl_slot: running in slot $(basename "$got")"; "$@"
}
main "$@"; exit $?
