#!/bin/zsh
# resume the sauce surfaces until all frames exist (small batches keep memory low)
for k in {1..60}; do
  L=($(python3 -c "import os;print(*[i for i in range(343) if not os.path.exists(f'work/sauce/f{i:04d}.npz')][:36])")); [[ ${#L} -eq 0 ]] && break
  NP=3 python3 src/sauce.py film $L
done
python3 src/sauce_vel.py      # smooth speeds for the motion blur
echo complete
