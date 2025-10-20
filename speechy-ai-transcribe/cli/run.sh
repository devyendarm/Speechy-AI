#!/bin/bash
# Easy launcher for Speechy Transcribe

cd "$(dirname "$0")"
source venv/bin/activate
speechy-transcribe "$@"

