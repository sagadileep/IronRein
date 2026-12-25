#!/bin/bash
# Iron Rein on the laptop, inside Linux for Windows (WSL). Same software versions as Colab. Everything it installs goes into /root/ironrein.
B=${IR_HOME:-/root/ironrein}; P="$B/env/bin/python"; export TMPDIR="$B/tmp" PYTHONNOUSERSITE=1; mkdir -p "$TMPDIR" results
install() {
  echo "First start: downloading the tools. This happens only once and takes a few minutes."
  python3 - "$B/micromamba" <<'PY' || return 1
import sys, urllib.request
urllib.request.urlretrieve("https://github.com/mamba-org/micromamba-releases/releases/latest/download/micromamba-linux-64", sys.argv[1])
PY
  chmod +x "$B/micromamba"; rm -rf "$B/env"
  "$B/micromamba" create -y -q -r "$B/root" -p "$B/env" --override-channels -c conda-forge python=3.13 pybullet=3.25 numpy=2.4.6 pip "libblas=*=*openblas" || return 1
  I="$P -m pip install --disable-pip-version-check --root-user-action ignore --progress-bar off -q"
  $I torch==2.14.1 --index-url https://download.pytorch.org/whl/cpu || $I torch==2.14.1 || return 1      # small version without graphics card, else the normal one
  $I stable-baselines3==2.9.2 gymnasium==1.4.0 cloudpickle==3.1.3 numpy==2.4.6 || return 1
  "$P" -c "import torch, pybullet, stable_baselines3, numpy; print('Tools ready:', torch.__version__, numpy.__version__)" || return 1
  touch "$B/ready_v1"
}
if [ ! -f "$B/ready_v1" ]; then
  install 2>&1 | tee results/install_log.txt
  [ -f "$B/ready_v1" ] || { echo; echo 'The installation did not work. Write "stopped" to Claude, the reason is saved.'; exit 1; }
fi
read -r -p "How many robots at the same time? (just press Enter for 1): " N; [[ "$N" =~ ^[1-8]$ ]] || N=1
exec "$P" run_laptop.py "$B" "$N"
