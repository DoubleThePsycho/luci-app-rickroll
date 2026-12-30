#!/usr/bin/env python3
"""Stand-in for `ucode -e SCRIPT DIR` as rotate calls it: print the list option
"name" of section "main" in DIR/rickroll_applied, one value per line. TEST USE ONLY."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uci  # noqa: E402

if len(sys.argv) != 4 or sys.argv[1] != "-e" or "cursor" not in sys.argv[2]:
    sys.stderr.write("ucode stub: only the name-list script of rotate is supported\n")
    sys.exit(1)
sys.stdout.reconfigure(newline="\n")
for sec in uci.parse(os.path.join(sys.argv[3], "rickroll_applied")):
    if sec.name == "main":
        v = sec.opts.get("name") or []
        for n in [v] if isinstance(v, str) else v:
            print(n)
