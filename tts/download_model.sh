#!/bin/bash
MODEL="facebook/mms-tts"
LANG="zho"
SAVE_PATH="../config/models/melo-tts-chinese"

if [ -z "$HUGGINGFACE_HUB_TOKEN" ]; then
  echo "请先设置 HUGGINGFACE_HUB_TOKEN"
  exit 1
fi

echo "Downloading $MODEL/$LANG to $SAVE_PATH ..."
hf download $MODEL --local-dir $SAVE_PATH --include "$LANG/*"
echo "✅ Done!"
