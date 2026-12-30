#!/bin/sh
set -e
cd "$(dirname "$0")"
python3 verify.py
sha256sum -c SHA256SUMS
