# SSH Certificate-Based Authentication with OpenSSH (All‑in‑One Guide)

This single Markdown file is a **complete, exam‑oriented** guide to implementing **SSH certificate‑based authentication** using **OpenSSH native certificates** (not X.509/TLS). It includes theory, step‑by‑step procedures, full scripts, workflow diagram (Mermaid + PNG fallback), troubleshooting, revocation, and an exam checklist.

---

## 📚 Why SSH Certificates (Short Answer for Exams)

* Replace per‑server `authorized_keys` sprawl with a **single trusted CA public key** on servers.
* Users present **short‑lived certificates** (signed public keys) instead of copying keys to servers.
* Centralized rotation and offboarding; minimal server touch.
* **Principals** (strings embedded in the cert) act like roles or identities checked by the server.
* **Not** X.509/TLS: OpenSSH uses its own lightweight certificate format via `ssh-keygen -s`.

---

## 🧠 Core Concepts (You Must Know)

### User vs Host Certificates

* **User certificate**: used by a human/service account to log into a server. **Do not** use `-h` when signing.
* **Host certificate**: used by a server to authenticate itself to clients. **Do** use `-h` when signing.

### Principals

* Strings embedded in the cert (e.g., `student`, `alice`, `devops`).
* Server checks principals in two modes:

  1. **Without** `AuthorizedPrincipalsFile`: one cert principal must equal the **Unix login name** you SSH into.
  2. **With** `AuthorizedPrincipalsFile`: the file lists allowed principals **per account**; any matching principal in the cert is accepted (does **not** need to equal the Unix name).

### Trust Root

* The server trusts a **CA public key** via `sshd_config`:

  ```
  TrustedUserCAKeys /etc/ssh/ssh_user_ca.pub
  ```

### Validity Window & Serial

* `-V` sets not‑before / not‑after window. Example: `-V -1h:+1d`.
* Validity is evaluated against the **server time**.
* `-z` sets the certificate serial. Prefer **monotonic** serials (e.g., a counter) for audit.

### Revocation (KRL)

* Maintain a **Key Revocation List (KRL)** and point `sshd_config` to it:

  ```
  RevokedKeys /etc/ssh/revoked_keys
  ```
* Update with `ssh-keygen -k -f /etc/ssh/revoked_keys ...` or use `-u -s CA.pub` to revoke **all** certs from a CA.

### File Modes (Exam Favorite)

* CA private key `0600` (root‑owned), CA public key `0644`.
* `~/.ssh` directory `0700`; keys and certs `0600`; `authorized_principals` `0600`.

---

## 📦 Repository Structure (Conceptual)

```
ssh-ca-exercise/
├── server_setup_ca.sh             # Create/ensure CA, configure sshd, optional principals
├── issue_user_cert.sh             # Sign USER public keys into OpenSSH USER certificates
├── ssh-auth-cert-workflow.mermaid # Mermaid diagram source
├── ssh-auth-cert-workflow.png     # PNG fallback of workflow
└── README.md                      # This all-in-one guide
```

> This file contains **full script sources** below so you can copy them into your repo directly.

---

## 🚀 Quick Start (Happy Path)

### 1) Server: Create/ensure CA & Configure sshd

```bash
sudo bash -c 'cat > /root/server_setup_ca.sh' <<'EOS'
# (Paste the full script from the Scripts section below)
EOS
sudo chmod +x /root/server_setup_ca.sh
sudo /root/server_setup_ca.sh --use-principals
```

This will:

* Create CA keypair at `/etc/ssh/ssh_user_ca[.pub]` if missing.
* Ensure `sshd_config` includes:

  ```
  TrustedUserCAKeys /etc/ssh/ssh_user_ca.pub
  AuthorizedPrincipalsFile %h/.ssh/authorized_principals   # because --use-principals
  ```
* Validate the config and **reload** sshd.

### 2) Client: Generate a user key & send public key

```bash
ssh-keygen -t ed25519 -C "student@lab" -f ~/.ssh/id_ed25519 -N ''
scp ~/.ssh/id_ed25519.pub student@SERVER:/tmp/student.pub
```

### 3) Server: Sign a **USER** certificate (no `-h`)

```bash
sudo bash -c 'cat > /root/issue_user_cert.sh' <<'EOS'
# (Paste the full script from the Scripts section below)
EOS
sudo chmod +x /root/issue_user_cert.sh

sudo /root/issue_user_cert.sh \
  --pub /tmp/student.pub \
  --principal student \
  --valid +3d

# Send cert back to client
scp /tmp/student-cert.pub student@CLIENT:~/.ssh/id_ed25519-cert.pub
```

### 4) Server (because principals are enforced): prepare target account

```bash
sudo -u student mkdir -p /home/student/.ssh
sudo -u student chmod 700 /home/student/.ssh
echo "student" | sudo tee /home/student/.ssh/authorized_principals >/dev/null
sudo -u student chmod 600 /home/student/.ssh/authorized_principals
```

### 5) (Recommended) Disable password & keyboard‑interactive auth

```bash
sudo sed -i 's/^#\?PasswordAuthentication.*/PasswordAuthentication no/' /etc/ssh/sshd_config
sudo sed -i 's/^#\?KbdInteractiveAuthentication.*/KbdInteractiveAuthentication no/' /etc/ssh/sshd_config
sudo systemctl reload ssh || sudo systemctl reload sshd
```

### 6) Client: Test login (verbose)

```bash
ssh -vvv -i ~/.ssh/id_ed25519 student@SERVER_IP
```

You should see the **user certificate** being offered and accepted.

---

## 🔄 Multiple Clients / Principals

Sign many keys at once:

```bash
sudo /root/issue_user_cert.sh \
  --dir /tmp/pubkeys \
  --principal "student,devops" \
  --valid +1w
```

On the server, ensure the target account’s `~/.ssh/authorized_principals` contains one principal per line.

---

## ❌ Revocation with KRL

Create or update the KRL and point `sshd_config` to it:

```bash
# Revoke a specific certificate (or public key)
sudo ssh-keygen -k -f /etc/ssh/revoked_keys /tmp/student-cert.pub

# Revoke *all* certs signed by a CA (dangerous; rotates the trust root)
sudo ssh-keygen -k -f /etc/ssh/revoked_keys -u -s /etc/ssh/ssh_user_ca.pub

# Ensure in /etc/ssh/sshd_config:
# RevokedKeys /etc/ssh/revoked_keys
sudo systemctl reload ssh || sudo systemctl reload sshd
```

---

## 🧩 Troubleshooting (Exam‑Style)

* **Permission denied (publickey)**

  * Client: `~/.ssh` `0700`, key & cert `0600`.
  * Server: if using principals, `~/.ssh/authorized_principals` exists and is `0600`.
  * `TrustedUserCAKeys` path is correct and readable.

* **User cert rejected**

  * Did you accidentally create a **host** cert (used `-h`)? User certs must be signed **without** `-h`.
  * Principal mismatch (see Principals section).
  * Validity window expired or server clock skew.

* **Still failing**

  * Server logs: `sudo journalctl -u ssh -f` or check `/var/log/auth.log`.
  * Client debug: `ssh -vvv -i ~/.ssh/id_ed25519 USER@HOST`.

---

## 🔐 Security Hardening Ideas

* Prefer **short‑lived certs** (hours–days) + an automated signer (Vault/Teleport/Smallstep).
* Separate CAs per environment (prod vs. staging).
* Use cert **extensions** (`ssh-keygen -O ...`) to restrict sessions (e.g., `no-pty`, `force-command`, `source-address=1.2.3.4/32`).
* Protect CA private key (HSM/offline backup), rotate CA, and log serial issuance.

---

## 🧭 Workflow Diagram (Mermaid + PNG Fallback)

> Works on GitHub and other Mermaid‑enabled viewers; keep the PNG for offline use.

```mermaid
graph TD
    %% Server Setup Phase
    A[🖥️ SERVER: Start Setup] --> B[Generate SSH CA Key Pair<br/>ssh-keygen -f /etc/ssh/ssh_user_ca -t ed25519]
    B --> C[Configure sshd_config<br/>Add TrustedUserCAKeys]
    C --> D[Reload SSH Service<br/>systemctl reload ssh]
    
    %% Client Setup Phase (Can run parallel with server setup)
    E[💻 CLIENT: Start Setup] --> F[Generate User Key Pair<br/>ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519]
    F --> G[Extract Public Key<br/>cat ~/.ssh/id_ed25519.pub]
    
    %% Synchronization Point
    D --> H{Server CA Ready?}
    G --> I{Client Key Ready?}
    H --> J[📋 SYNC: Transfer Public Key<br/>Client → Server]
    I --> J
    
    %% Certificate Signing Phase (Must be sequential)
    J --> K[SERVER: Save Client Public Key<br/>cat > /tmp/student.pub]
    K --> L[SERVER: Sign USER Certificate<br/>ssh-keygen -s /etc/ssh/ssh_user_ca<br/>-I 'lab-user' -n 'student' -V +1d]
    L --> M[SERVER: Generate /tmp/student-cert.pub]
    
    %% Certificate Transfer Phase
    M --> N[📋 SYNC: Transfer Certificate<br/>Server → Client]
    N --> O[CLIENT: Install Certificate<br/>cat > ~/.ssh/id_ed25519-cert.pub]
    O --> P[CLIENT: Set Permissions<br/>chmod 600 ~/.ssh/id_ed25519-cert.pub]
    
    %% Testing Phase
    P --> Q[🔐 TEST: SSH Login with Certificate<br/>ssh -i ~/.ssh/id_ed25519 student@server]
    Q --> R{Login Successful?}
    
    %% Optional Security Hardening
    R -->|✅ Yes| S[Optional: Disable Password Auth<br/>PasswordAuthentication no]
    S --> T[✅ COMPLETE: Certificate Auth Working]
    
    %% Error Handling
    R -->|❌ No| U[🔍 TROUBLESHOOT]
    U --> V[Check SSH logs<br/>tail -f /var/log/auth.log]
    U --> W[Verify permissions<br/>chmod 700 ~/.ssh]
    U --> X[Test with verbose SSH<br/>ssh -vvv]
    V --> Y[Fix Issues]
    W --> Y
    X --> Y
    Y --> Q
    
    %% Parallel Processes Indication
    subgraph "Phase 1: Independent Setup (Can Run Parallel)"
        A
        B
        C
        D
        E
        F
        G
    end
    
    subgraph "Phase 2: Certificate Lifecycle (Must Run Sequential)"
        J
        K
        L
        M
        N
        O
        P
    end
    
    subgraph "Phase 3: Testing & Hardening"
        Q
        R
        S
        T
    end
    
    subgraph "Error Recovery Loop"
        U
        V
        W
        X
        Y
    end
    
    %% Styling
    classDef serverNode fill:#e1f5fe,stroke:#0277bd,stroke-width:2px
    classDef clientNode fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    classDef syncNode fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    classDef testNode fill:#e8f5e8,stroke:#2e7d32,stroke-width:2px
    classDef errorNode fill:#ffebee,stroke:#c62828,stroke-width:2px
    
    class A,B,C,D,K,L,M serverNode
    class E,F,G,O,P clientNode
    class J,N syncNode
    class Q,R,S,T testNode
    class U,V,W,X,Y errorNode
```

For offline viewers:

![SSH Authentication Workflow](./ssh-auth-cert-workflow.png)

---

## 📜 Scripts (Copy‑Paste Ready)

> Place these files on the **server** (e.g., under `/root/`) and make them executable.

### `server_setup_ca.sh`

```bash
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

echo "[NEXT] Use issue_user_cert.sh on the server to sign client public keys into SSH USER certificates."
```

### `issue_user_cert.sh` (USER certs, not host)

```bash
#!/usr/bin/env bash
# issue_user_cert.sh
# Purpose: Sign one or multiple USER public keys into OpenSSH USER certificates.
# Idempotent-ish: overwrites old cert if --force specified, else refuses if cert exists.
set -euo pipefail

CA_KEY="/etc/ssh/ssh_user_ca"     # must match server_setup_ca.sh
VALIDITY="+1d"                    # ssh-keygen -V format (e.g., +4h, +1w, -1h:+1d)
IDENTITY_PREFIX="lab-user"
FORCE="false"
OUT_DIR=""                        # default: next to each .pub
PRINCIPALS=""                     # comma-separated; if empty, derive from filename stem
SERIAL=""                         # optional: if empty, use epoch seconds

usage() {
  cat <<'USAGE'
Usage:
  sudo ./issue_user_cert.sh --pub /path/to/user.pub [--principal student] [--valid +1d] [--id-prefix NAME] [--out-dir DIR] [--serial N] [--force]
  sudo ./issue_user_cert.sh --dir /tmp/pubkeys       [--principal LIST]   [--valid +1d] [--id-prefix NAME] [--out-dir DIR] [--serial N] [--force]

Options:
  --pub PATH           Sign a single SSH public key file (*.pub)
  --dir DIR            Sign all *.pub files under DIR
  --principal VALUE    Comma-separated principals (login/roles). If omitted, use filename stem (e.g., alice.pub -> alice)
  --valid VALUE        ssh-keygen -V validity window. Default: +1d   (examples: +4h, +1w, -1h:+2d)
  --id-prefix VALUE    Certificate identity prefix. Default: lab-user
  --out-dir DIR        Where to write certs. Default: next to the input .pub
  --serial N           Serial number for the cert. Default: epoch seconds
  --force              Overwrite existing *-cert.pub if present

Notes:
  - Run on the server that holds the CA key (/etc/ssh/ssh_user_ca).
  - Output files are named like input but with "-cert.pub" suffix (OpenSSH USER cert).
  - This script issues USER certificates (no -h flag).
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
    --serial) SERIAL="$2"; shift 2;;
    --force) FORCE="true"; shift;;
    -h|--help) usage; exit 0;;
    *) echo "Unknown arg: $1"; usage; exit 1;;
  esac
done

if [[ -z "$DIR_MODE" ]]; then usage; exit 1; fi
if [[ $EUID -ne 0 ]]; then echo "[ERROR] Please run as root/sudo."; exit 1; fi
if [[ ! -f "$CA_KEY" ]]; then echo "[ERROR] CA key not found at $CA_KEY. Run server_setup_ca.sh first."; exit 1; fi

sign_one() {
  local pubfile="$1"
  if [[ ! -f "$pubfile" ]]; then
    echo "[WARN] Skip missing: $pubfile"
    return 0
  fi

  local base stem outdir cert princ ident serial
  base="$(basename "$pubfile")"
  stem="${base%.pub}"
  outdir="${OUT_DIR:-$(dirname "$pubfile")}"
  cert="${outdir}/${stem}-cert.pub"

  princ="$PRINCIPALS"
  if [[ -z "$princ" ]]; then princ="$stem"; fi

  if [[ -f "$cert" && "$FORCE" != "true" ]]; then
    echo "[SKIP] Cert exists: $cert (use --force to overwrite)"
    return 0
  fi

  ident="${IDENTITY_PREFIX}-$(date +%F)-${stem}"
  serial="${SERIAL:-$(date +%s)}"

  echo "[INFO] Signing USER cert: $pubfile -> $cert"
  ssh-keygen -s "$CA_KEY" \
    -I "$ident" \
    -n "$princ" \
    -V "$VALIDITY" \
    -z "$serial" \
    "$pubfile" >/dev/null

  # OpenSSH writes "<pubfile>-cert.pub" next to input
  local generated="${pubfile}-cert.pub"
  if [[ "$generated" != "$cert" ]]; then
    mv -f "$generated" "$cert"
  fi
  chmod 644 "$cert"
  echo "[OK] USER cert: $cert  (principals: $princ; validity: $VALIDITY; id: $ident; serial: $serial)"
}

if [[ "$DIR_MODE" == "single" ]]; then
  sign_one "$PUB"
else
  shopt -s nullglob
  for f in "$PUB"/*.pub; do
    sign_one "$f"
  done
fi

echo "[DONE] All requested USER certs issued."
```

---

## ✅ Verification Checklist (Self‑Audit)

| Requirement                          | Status |
| ------------------------------------ | ------ |
| Generate CA key                      | ✅      |
| Configure server to trust CA         | ✅      |
| (Optional) Enable principals file    | ✅      |
| Generate client key pair             | ✅      |
| Sign **user** cert (no `-h`)         | ✅      |
| Deploy cert to client                | ✅      |
| (Recommended) Disable passwords      | ✅      |
| Verify SSH login (verbose)           | ✅      |
| Multi‑client/multi‑principal support | ✅      |
| KRL revocation mechanism             | ✅      |

---

## 🔖 References (Authoritative)

* `man ssh-keygen` (CERTIFICATES; options `-s`, `-I`, `-n`, `-V`, `-z`, `-O`, `-k`)
* `man sshd_config` (Directives: `TrustedUserCAKeys`, `AuthorizedPrincipalsFile`, `RevokedKeys`)
* `man ssh_config` (Client options: `IdentityFile`, `CertificateFile`)

---

## 📝 Exam Crib Sheet (Memorize)

1. **User vs Host**: User cert → *no* `-h`; Host cert → *with* `-h`.
2. **Server trust**: `TrustedUserCAKeys /etc/ssh/ssh_user_ca.pub`.
3. **Principals logic**:

   * No `AuthorizedPrincipalsFile` → principal must equal login name.
   * With it → principal must be listed in the account’s file.
4. **Validity**: `-V -1h:+1d` style; **server clock** decides.
5. **Serial**: `-z <number>`; keep monotonic for audit.
6. **Revocation**: `ssh-keygen -k -f /etc/ssh/revoked_keys [items...]`; `-u -s CA.pub` to revoke a CA.
7. **Permissions**: CA key `0600`; `~/.ssh` `0700`; keys & certs `0600`; principals file `0600`.

---

**End of All‑in‑One Guide.**

