#!/usr/bin/env bash
# One-command setup for a Linux computer with no screen or graphics card (e.g. a Claude cloud session).
# Needs Python 3.13 and Ubuntu/Debian; run as root. Safe to run again.
#   bash setup_linux.sh
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

# FFmpeg + software graphics drivers (Blender draws on the processor)
need=()
command -v ffmpeg >/dev/null || need+=(ffmpeg)
for p in libegl1 libegl-mesa0 libgl1-mesa-dri mesa-vulkan-drivers; do
  dpkg -s "$p" >/dev/null 2>&1 || need+=("$p")
done
if [ ${#need[@]} -gt 0 ]; then
  apt-get update -q
  DEBIAN_FRONTEND=noninteractive apt-get install -y -q "${need[@]}"
fi

# Python packages, the offline voice, and Blender's official Python package
python3 -m pip install -q --root-user-action=ignore -r requirements.txt kokoro-onnx bpy==5.2.6

# A "blender" command for the project to find (never replaces a real Blender)
if ! command -v blender >/dev/null; then
  { echo "#!$(command -v python3)"; tail -n +2 tools/blender_launcher.py; } > /usr/local/bin/blender
  chmod +x /usr/local/bin/blender
fi

# First time only: use the offline voice
if [ ! -f settings.json ]; then
  sed 's/"provider": "edge"/"provider": "kokoro"/' settings.example.json > settings.json
fi

python3 setup_check.py --kokoro
