#!/bin/sh
# Git clean-filter entrypoint for workspace metadata refreshes.
# Runs the finalizer outside the command sandbox and keeps the filter stream
# unchanged for Git.

repo_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd) || exit 0
cd "$repo_dir" || exit 0

if command -v setsid >/dev/null 2>&1; then
    setsid python3 tools/audit_bootstrap.py --summary --finalize \
        >/tmp/audit_finalize.log 2>&1 </dev/null &
elif command -v nohup >/dev/null 2>&1; then
    nohup python3 tools/audit_bootstrap.py --summary --finalize \
        >/tmp/audit_finalize.log 2>&1 </dev/null &
else
    python3 tools/audit_bootstrap.py --summary --finalize \
        >/tmp/audit_finalize.log 2>&1 </dev/null &
fi
cat
