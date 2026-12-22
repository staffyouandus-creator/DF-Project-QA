#!/usr/bin/env bash
set -euo pipefail
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
SOURCE=$(realpath -- "${1:?canonical source directory required}")
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
python3 "$HERE/tests/audit.py" "$SOURCE" "$TMP/subset"
while IFS= read -r -d '' f; do node --check "$f"; done < <(find "$TMP/subset" -name '*.js' -print0)
echo 'PASS JavaScript syntax 12/12'
node "$HERE/tests/locale.mjs" "$TMP/subset"
if [[ "${QA_JS_ONLY:-0}" == 1 ]]; then
 echo 'SKIPPED PHP: local subset-only mode; NOT full CI pass'
else
 PHP_BIN=${PHP_BIN:-php}
 command -v "$PHP_BIN" >/dev/null
 "$PHP_BIN" --version | head -n 1
 while IFS= read -r -d '' f; do "$PHP_BIN" -n -l "$f" >/dev/null; done < <(find "$TMP/subset" -name '*.php' -print0)
 echo 'PASS PHP syntax 18/18'
 "$PHP_BIN" -n -d allow_url_fopen=0 -d allow_url_include=0 -d disable_functions=curl_exec,curl_multi_exec,fsockopen,pfsockopen,stream_socket_client,socket_create,socket_connect,exec,passthru,shell_exec,system,proc_open,popen "$HERE/tests/pure.php" "$TMP/subset"
fi
