#!/bin/bash
# The Second Chance on the laptop, inside Linux for Windows (WSL). Everything it installs goes into /root/ironrein.
B=${IR_HOME:-/root/ironrein}; E="$B/env_llm"; P="$E/bin/python"; mkdir -p "$B/tmp" "$B/hf" night3; export TMPDIR="$B/tmp" PYTHONNOUSERSITE=1 HF_HOME="$B/hf"
exec 9>"$B/night.lock"; flock -n 9 || { echo "It is already running in another window."; exit 1; }
gpu() { "$P" -c "import torch,sys; ok=torch.cuda.is_available(); print('Graphics card:', torch.cuda.get_device_name(0) if ok else 'NOT FOUND', '| torch', torch.__version__); sys.exit(not ok)"; }
install() {
  echo "First start: downloading the tools, about 3 GB. This happens only once."
  nvidia-smi -L || /usr/lib/wsl/lib/nvidia-smi -L || { echo "Linux cannot see the graphics card."; return 1; }
  if [ ! -x "$B/micromamba" ]; then
    python3 -c "import urllib.request; urllib.request.urlretrieve('https://github.com/mamba-org/micromamba-releases/releases/latest/download/micromamba-linux-64', '$B/micromamba')" || return 1
    chmod +x "$B/micromamba"
  fi
  [ -x "$P" ] || "$B/micromamba" create -y -q -r "$B/root" -p "$E" --override-channels -c conda-forge python=3.13 pip || return 1
  I="$P -m pip install --disable-pip-version-check --root-user-action ignore --progress-bar off -q"
  $I torch==2.15.0 || return 1
  $I transformers==5.27.1 accelerate==1.16.0 bitsandbytes==0.51.0 peft==0.22.0 numpy==2.5.3 || return 1
  gpu || for c in cu128 cu126; do echo "Older graphics driver, trying another version ($c)."; $I --force-reinstall --no-deps torch --index-url https://download.pytorch.org/whl/$c && gpu && break; done
  gpu || { echo "The graphics card does not work with these tools."; return 1; }
  touch "$B/ready_llm1"
}
free=$(df -BG --output=avail "$B" | tail -1 | tr -dc 0-9); echo "Free space: ${free} GB"
if [ ! -f "$B/ready_llm1" ]; then
  [ "$free" -ge 25 ] || { echo "Not enough space, 25 GB are needed."; exit 1; }
  install 2>&1 | tee night3/install_log.txt
  [ -f "$B/ready_llm1" ] || { echo; echo 'The installation did not work. Write "stopped" to Claude, the reason is saved.'; exit 1; }
fi
gpu || exit 1
M="${2:-HuggingFaceTB/SmolLM3-3B}"; READY="$B/model_ready_$(basename "$M")"
if [ ! -f "$READY" ]; then
  echo "Downloading the model $M, about 6 to 8 GB. Only once."
  for i in 1 2 3; do "$P" -c "import sys; from huggingface_hub import snapshot_download as s; s(sys.argv[1], ignore_patterns=['*.gguf','*.bin','onnx/*','consolidated*'])" "$M" && touch "$READY" && break; sleep 10; done
  [ -f "$READY" ] || { echo 'The model could not be downloaded. Write "stopped" to Claude.'; exit 1; }
fi
export HF_HUB_OFFLINE=1
"$P" -u "${1:-night4.py}"
