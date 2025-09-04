#!/usr/bin/env bash
# server_setup_ca.sh
# Purpose: Create OpenSSH User CA, configure sshd to trust it, and reload sshd.
# Idempotent: safe to run multiple times.
set -euo pipefail

CA_KEY_DEFAULT="/etc/ssh/ssh_user_ca"
SSHD_CONFIG="/etc/ssh/sshd_config"
USE_PRINCIPALS="false"     # set true to add AuthorizedPrincipalsFile
PRINCIPALS_FILE="%h/.ssh/authorized_principals"
CA_KEY="${CA_KEY_DEFAULT}"
ALGO="ed25519"

usage() {
  cat <<'USAGE'
Usage:
  sudo ./server_setup_ca.sh [--ca-key /path/to/ssh_user_ca] [--use-principals]

Options:
  --ca-key PATH        Path (without .pub) for the CA key. Default: /etc/ssh/ssh_user_ca
  --use-principals     Also enforce AuthorizedPrincipalsFile %h/.ssh/authorized_principals
Notes:
  - Run as root/sudo. Generates CA key if missing, appends TrustedUserCAKeys if absent,
    and reloads sshd. Validates config with `sshd -t` before reloading.
USAGE
}

# Parse args
while [[ $# -gt 0 ]]; do
  case "$1" in
    --ca-key)
      CA_KEY="$2"; shift 2;;
    --use-principals)
      USE_PRINCIPALS="true"; shift;;
    -h|--help)
      usage; exit 0;;
    *)
      echo "Unknown arg: $1"; usage; exit 1;;
  esac
done

# Require root
if [[ $EUID -ne 0 ]]; then
  echo "[ERROR] Please run as root or with sudo."
  exit 1
fi

# 1) Create CA keypair if missing
if [[ -f "$CA_KEY" && -f "${CA_KEY}.pub" ]]; then
  echo "[INFO] CA key already exists at: $CA_KEY"
else
  echo "[INFO] Generating SSH User CA key at: $CA_KEY"
  ssh-keygen -f "$CA_KEY" -t "$ALGO" -N '' -C "OpenSSH User CA"
  chmod 600 "$CA_KEY"
  chmod 644 "${CA_KEY}.pub"
fi

# 2) Backup sshd_config once
backup="${SSHD_CONFIG}.bak.$(date +%Y%m%d_%H%M%S)"
cp -a "$SSHD_CONFIG" "$backup"
echo "[INFO] Backed up $SSHD_CONFIG -> $backup"

# 3) Ensure TrustedUserCAKeys line exists and points to CA pub
if ! grep -Eiq "^\s*TrustedUserCAKeys\s+" "$SSHD_CONFIG"; then
  echo "[INFO] Adding TrustedUserCAKeys to $SSHD_CONFIG"
  {
    echo ""
    echo "# === OpenSSH User CA (added by server_setup_ca.sh) ==="
    echo "TrustedUserCAKeys ${CA_KEY}.pub"
  } >> "$SSHD_CONFIG"
else
  # Update existing path if different
  current_path="$(awk '/^\s*TrustedUserCAKeys/{print $2}' "$SSHD_CONFIG" | tail -n1 || true)"
  if [[ "$current_path" != "${CA_KEY}.pub" ]]; then
    echo "[INFO] Updating TrustedUserCAKeys path from '$current_path' to '${CA_KEY}.pub'"
    sed -i -E "s|^\s*TrustedUserCAKeys\s+.*$|TrustedUserCAKeys ${CA_KEY}.pub|g" "$SSHD_CONFIG"
  else
    echo "[INFO] TrustedUserCAKeys already set correctly."
  fi
fi

# 4) Optionally enforce principals
if [[ "$USE_PRINCIPALS" == "true" ]]; then
  if ! grep -Eiq "^\s*AuthorizedPrincipalsFile\s+" "$SSHD_CONFIG"; then
    echo "[INFO] Adding AuthorizedPrincipalsFile to $SSHD_CONFIG"
    echo "AuthorizedPrincipalsFile ${PRINCIPALS_FILE}" >> "$SSHD_CONFIG"
  else
    echo "[INFO] AuthorizedPrincipalsFile already present."
  fi
fi

# 5) Validate config, then reload
echo "[INFO] Validating sshd config..."
if ! sshd -t -f "$SSHD_CONFIG"; then
  echo "[ERROR] sshd -t validation failed. Restoring backup..."
  cp -a "$backup" "$SSHD_CONFIG"
  exit 1
fi

echo "[INFO] Reloading sshd..."
if command -v systemctl >/dev/null 2>&1; then
  systemctl reload ssh 2>/dev/null || systemctl reload sshd 2>/dev/null || systemctl restart ssh || systemctl restart sshd
else
  service ssh reload 2>/dev/null || service ssh restart
fi

echo "[OK] SSHD now trusts CA pubkey at ${CA_KEY}.pub"
if [[ "$USE_PRINCIPALS" == "true" ]]; then
  echo "[NOTE] Principals are enforced. Create ~/.ssh/authorized_principals for each account allowed to log in."
fi

echo "[NEXT] Use issue_user_cert.sh on the server to sign client public keys into SSH certificates."
