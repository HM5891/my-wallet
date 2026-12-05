#!/bin/bash
# Adds the offline ticket reader (tesseract.js) into www/ocr during the build.
# If anything fails, the reader is skipped and the app still builds fine.
set -e
mkdir -p www/ocr
cleanup(){ rm -rf www/ocr; echo "ticket reader skipped"; }
trap 'cleanup' ERR
npm install --no-save tesseract.js@5.1.1 @tesseract.js-data/eng@1.0.0
cp node_modules/tesseract.js/dist/tesseract.min.js www/ocr/tesseract.min.js
cp node_modules/tesseract.js/dist/worker.min.js www/ocr/worker.min.js
C=node_modules/tesseract.js-core
ok=0
for f in tesseract-core-simd-lstm.wasm.js tesseract-core-simd.wasm.js; do
  if [ -f "$C/$f" ]; then cp "$C/$f" www/ocr/core-simd.js; ok=1; break; fi
done
[ "$ok" = 1 ]
ok=0
for f in tesseract-core-lstm.wasm.js tesseract-core.wasm.js; do
  if [ -f "$C/$f" ]; then cp "$C/$f" www/ocr/core.js; ok=1; break; fi
done
[ "$ok" = 1 ]
L=$(find node_modules/@tesseract.js-data/eng -path '*4.0.0_best_int*' -name 'eng.traineddata.gz' | head -1)
if [ -z "$L" ]; then L=$(find node_modules/@tesseract.js-data/eng -name 'eng.traineddata.gz' | head -1); fi
[ -n "$L" ]
cp "$L" www/ocr/eng.traineddata.gz
ls -lh www/ocr
echo "ticket reader ready"
