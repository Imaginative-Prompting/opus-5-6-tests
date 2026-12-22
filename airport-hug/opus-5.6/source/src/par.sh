#!/bin/bash
# par.sh "cmd1" "cmd2" ... : run commands side by side, wait for all, print each one's output, fail if any failed
d=$(mktemp -d "$(dirname "$0")/../work/tmp/par.XXXXXX"); i=0; pids=()
for c in "$@"; do bash -c "$c" > "$d/$i.log" 2>&1 < /dev/null & pids+=($!); i=$((i+1)); done
rc=0; for k in "${!pids[@]}"; do wait "${pids[$k]}"; r=$?; [ $r -ne 0 ] && rc=$r; echo "== [$k] exit $r: ${@:$((k+1)):1}"; tail -${PAR_TAIL:-12} "$d/$k.log"; done
rm -rf "$d"; exit $rc
