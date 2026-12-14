#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
root=$PWD
out="$root/rendered"
mkdir -p "$out"
P=${PYTHON:-python3}
render_hero() (
  cd hero
  "$P" intro.py export
  "$P" score.py
  ffmpeg -y -v error -i picture.mp4 -i score.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest "$out/HENU-Kit-Reveal.mp4"
)
render_editorial() (
  cd editorial
  "$P" render.py
  "$P" sound.py
  bash finalize.sh
  cp HENU-Kit-Editorial-14s.mp4 "$out/"
)
render_short() (
  cd short
  cat > fonts.conf <<CONF
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">
<fontconfig>
<dir>$root/reference/short-fonts</dir>
<dir>/usr/share/fonts/opentype/noto</dir>
<cachedir>$PWD/cache/fontconfig</cachedir>
</fontconfig>
CONF
  FONTCONFIG_FILE="$PWD/fonts.conf" "${CAIRO_PYTHON:-$P}" picture.py render
  "$P" score.py
  ffmpeg -y -v error -i vision.mp4 -i score.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart -metadata title='HENU Kit · 资料库' -shortest "$out/HENU-Kit-Spines-11s.mp4"
)
case "${1:-all}" in
  hero) render_hero ;;
  editorial) render_editorial ;;
  short) render_short ;;
  all) render_hero; render_editorial; render_short ;;
  *) echo 'Usage: bash render.sh [all|hero|editorial|short]' >&2; exit 2 ;;
esac
