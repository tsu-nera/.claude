#!/bin/bash
# tap.sh <text-regex> : tap center of first element whose ui.sh line matches
line=$(~/.claude/skills/android-adb/scripts/ui.sh | grep -E -m1 "$1")
[ -z "$line" ] && { echo "not found: $1" >&2; exit 1; }
b=$(echo "$line" | grep -oE '\[[0-9]+,[0-9]+\]\[[0-9]+,[0-9]+\]' | tail -1)
read x1 y1 x2 y2 < <(echo "$b" | tr -c '0-9' ' ')
adb shell input tap $(( (x1+x2)/2 )) $(( (y1+y2)/2 ))
echo "tapped: $line"
