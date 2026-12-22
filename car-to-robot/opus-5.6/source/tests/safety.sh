#!/bin/zsh
# regrade the complete 720p version with the current comp and sound -> out/film.mp4 (fallback until the final frames are complete)
o=work/film2; rm -rf $o; mkdir -p $o; export PYTHONPATH=src; py=work/venv/bin/python
$py - <<'PY'
import json; V=json.load(open('work/v1p/sunvis.json')); W=json.load(open('work/v1np/sunvis.json')); V={k:v for k,v in V.items() if int(k)<=345}; V.update({k:v for k,v in W.items() if int(k)>=346}); json.dump(V,open('work/film2/sunvis.json','w')); print(len(V),'sun samples')
PY
for r in "v1 0 86" "v1 87 172" "v1 173 259" "v1 260 345" "v1n 346 517"; do set -- ${=r}; nice -n 6 $py src/comp.py work/$1 $o $2 $3 & done; wait
echo "frames $(ls $o | grep -c png)"; [[ -f work/final_done ]] && { echo "final film already delivered, safety film not installed"; exit 0; }; tests/encode.sh $o 14
