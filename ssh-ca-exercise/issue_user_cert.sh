#!/usr/bin/env bash
# issue_user_cert.sh
# Purpose: Sign one or multiple user public keys into OpenSSH user certificates.
# Idempotent-ish: overwrites old cert if --force specified, else refuses if cert exists.
set -euo pipefail

CA_KEY="/etc/ssh/ssh_user_ca"     # must match server_setup_ca.sh
VALIDITY="+1d"                    # ssh-keygen -V format (e.g., +4h, +1w, -1h:+1d)
IDENTITY_PREFIX="lab-user"
FORCE="false"
OUT_DIR=""                        # default: next to each .pub
PRINCIPALS=""                     # comma-separated; if empty, derive from filename stem

usage() {
  cat <<'USAGE'
Usage:
  sudo ./issue_user_cert.sh --pub /path/to/user.pub [--principal student] [--valid +1d] [--id-prefix NAME] [--out-dir DIR] [--force]
  sudo ./issue_user_cert.sh --dir /tmp/pubkeys [--principal LIST] [--valid +1d] [--id-prefix NAME] [--out-dir DIR] [--force]

Options:
  --pub PATH           Sign a single SSH public key file (*.pub)
  --dir DIR            Sign all *.pub files under DIR
  --principal VALUE    Comma-separated principals (login names). If omitted, use filename stem (e.g., alice.pub -> alice)
  --valid VALUE        ssh-keygen -V validity window. Default: +1d   (examples: +4h, +1w, -1h:+2d)
  --id-prefix VALUE    Certificate identity prefix. Default: lab-user
  --out-dir DIR        Where to write certs. Default: next to the input .pub
  --force              Overwrite existing *-cert.pub if present

Notes:
  - Run on the server that holds the CA key (/etc/ssh/ssh_user_ca).
  - Output files are named like input but with "-cert.pub" suffix (OpenSSH user cert).
USAGE
}

PUB=""
DIR_MODE=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --pub) PUB="$2"; DIR_MODE="single"; shift 2;;
    --dir) PUB="$2"; DIR_MODE="batch"; shift 2;;
    --principal) PRINCIPALS="$2"; shift 2;;
    --valid) VALIDITY="$2"; shift 2;;
    --id-prefix) IDENTITY_PREFIX="$2"; shift 2;;
    --out-dir) OUT_DIR="$2"; shift 2;;
    --force) FORCE="true"; shift;;
    -h|--help) usage; exit 0;;
    *) echo "Unknown arg: $1"; usage; exit 1;;
  esac
done

if [[ -z "$DIR_MODE" ]]; then
  usage; exit 1
fi

if [[ $EUID -ne 0 ]]; then
  echo "[ERROR] Please run as root/sudo."
  exit 1
fi
if [[ ! -f "$CA_KEY" ]]; then
  echo "[ERROR] CA key not found at $CA_KEY. Run server_setup_ca.sh first."
  exit 1
fi

sign_one() {
  local pubfile="$1"
  if [[ ! -f "$pubfile" ]]; then
    echo "[WARN] Skip missing: $pubfile"
    return 0
  fi
  local base name stem cert outdir
  base="$(basename "$pubfile")"
  stem="${base%.pub}"
  outdir="${OUT_DIR:-$(dirname "$pubfile")}"
  cert="${outdir}/${stem}-cert.pub"

  local princ="$PRINCIPALS"
  if [[ -z "$princ" ]]; then
    # derive principal from filename stem
    princ="$stem"
  fi

  if [[ -f "$cert" && "$FORCE" != "true" ]]; then
    echo "[SKIP] Cert exists: $cert (use --force to overwrite)"
    return 0
  fi

  local ident="${IDENTITY_PREFIX}-$(date +%F)-${stem}"

  echo "[INFO] Signing $pubfile -> $cert"
  ssh-keygen -s "$CA_KEY" \
    -I "$ident" \
    -n "$princ" \
    -V "$VALIDITY" \
    -z "$(date +%s)" \
    -h \
    "$pubfile" >/dev/null

  # OpenSSH writes <pubfile>-cert.pub alongside input; move to outdir if different
  local generated="${pubfile%-pub}+cert.pub" # just a placeholder, actual is "$pubfile"-cert.pub
  generated="${pubfile}-cert.pub"           # actual
  if [[ "$generated" != "$cert" ]]; then
    mv -f "$generated" "$cert"
  fi
  chmod 644 "$cert"
  echo "[OK] Created: $cert  (principals: $princ; validity: $VALIDITY; id: $ident)"
}

if [[ "$DIR_MODE" == "single" ]]; then
  sign_one "$PUB"
else
  shopt -s nullglob
  for f in "$PUB"/*.pub; do
    sign_one "$f"
  done
fi

echo "[DONE] All requested keys signed."
