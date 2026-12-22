#!/usr/bin/env bash
set -euo pipefail
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
SOURCE=$(realpath -- "${1:?adapted source directory required}")
PYTHON_BIN=${PYTHON_BIN:-python3}
PHP_BIN=${PHP_BIN:-php}
"$PYTHON_BIN" "$HERE/check.py" "$SOURCE" "$HERE/adapted-manifest.json"
php_count=0;js_count=0
"$PHP_BIN" --version | head -n 1
while IFS= read -r -d '' f; do "$PHP_BIN" -n -l "$f" >/dev/null; php_count=$((php_count+1)); done < <(find "$SOURCE" -name '*.php' -print0)
while IFS= read -r -d '' f; do node --check "$f"; js_count=$((js_count+1)); done < <(find "$SOURCE" \( -name '*.js' -o -name '*.mjs' -o -name '*.cjs' \) -print0)
printf 'PASS PHP syntax %d ; JS syntax %d\n' "$php_count" "$js_count"
# Only exact, reviewed synthetic test entrypoints; no runtime dependency installation.
"$PHP_BIN" -n -d allow_url_fopen=0 -d allow_url_include=0 -d disable_functions=curl_exec,curl_multi_exec,fsockopen,pfsockopen,stream_socket_client,socket_create,socket_connect,exec,passthru,shell_exec,system,proc_open,popen "$SOURCE/php/tests.php"
node "$SOURCE/js/test-components.cjs"
node "$SOURCE/js/test-dom.cjs"
"$PYTHON_BIN" "$SOURCE/visual/validate.py"
"$PYTHON_BIN" "$SOURCE/infrastructure/tests/test_contracts.py"
node --test "$SOURCE/infrastructure/tests/test_worker.mjs"
echo 'PASS aggregate offline synthetic runtime suite'

