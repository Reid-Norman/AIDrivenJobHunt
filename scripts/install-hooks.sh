#!/usr/bin/env bash
# Installs a pre-push hook that runs the privacy scan, with your private denylist,
# over the working tree and the full history. A finding blocks the push.
#
#   PRIVACY_DENYLIST=~/private/denylist.txt scripts/install-hooks.sh
#
# The denylist must live outside this repository. Put one identifier per line:
# your name, phone, email, employers, schools, account and file IDs, local paths.
set -euo pipefail
root="$(git rev-parse --show-toplevel)"
: "${PRIVACY_DENYLIST:?Set PRIVACY_DENYLIST to the path of your private denylist file}"
hook="$root/.git/hooks/pre-push"
cat > "$hook" <<EOF
#!/usr/bin/env bash
exec python3 "$root/scripts/privacy_scan.py" --history --denylist "$PRIVACY_DENYLIST"
EOF
chmod +x "$hook"
echo "pre-push privacy scan installed (denylist: $PRIVACY_DENYLIST)"
