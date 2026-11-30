#!/bin/bash
# yt-dlp web-client wrapper: fresh visitor data via bgutil deno script, then yt-dlp with PO token.
export PATH="$HOME/.deno/bin:$PATH" DENO_NO_PROMPT=1 DENO_NO_UPDATE_CHECK=1
VD=$(deno run --quiet --allow-env --allow-net --allow-ffi=$HOME/bgutil-ytdlp-pot-provider/server/node_modules --allow-write=$HOME/.cache/bgutil-ytdlp-pot-provider --allow-read=$HOME/.cache/bgutil-ytdlp-pot-provider,$HOME/bgutil-ytdlp-pot-provider/server/node_modules $HOME/bgutil-ytdlp-pot-provider/server/src/generate_once.ts 2>/dev/null | python3 -c "import json,sys; print(json.load(sys.stdin)['contentBinding'])")
if [ -z "$VD" ]; then echo "FAILED to get visitor data"; exit 1; fi
exec yt-dlp --no-playlist --impersonate chrome --js-runtimes deno --extractor-args "youtube:player_client=android_vr;po_token=bgutil:script-deno+android_vr;visitor_data=$VD" "$@"
