#!/bin/sh
set -e

OVERLEAF="${1:?usage: ./sync_report.sh <path to the local Overleaf git clone>}"
REPO="$(cd "$(dirname "$0")" && pwd)"
COMMIT="$(git -C "$REPO" rev-parse --short HEAD)"

git -C "$OVERLEAF" pull --ff-only
mkdir -p "$OVERLEAF/Assignment3/generated"
rsync -a --exclude ".*" "$REPO/report/generated/" "$OVERLEAF/Assignment3/generated/"
git -C "$OVERLEAF" add Assignment3/generated

if git -C "$OVERLEAF" diff --cached --quiet; then
    echo "Overleaf is already up to date."
else
    git -C "$OVERLEAF" commit -m "Sync figures and numbers from notebook commit $COMMIT"
    git -C "$OVERLEAF" push
fi
