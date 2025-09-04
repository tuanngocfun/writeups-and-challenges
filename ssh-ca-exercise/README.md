* On **GitHub** or any Mermaid-compatible Markdown viewer, the diagram renders **dynamically**.
* For offline readers or viewers without Mermaid support, the **PNG fallback** is still available.

Here’s the **final README.md**:

---

# **README.md**

```markdown
# SSH Certificate-Based Authentication Setup

This repository automates the setup of **SSH certificate-based authentication** using **OpenSSH native certificates**, fulfilling all requirements from the exercise.

---

## **📌 Exercise Requirements**

From the exercise document:

1. **Generate SSH key pairs** for the client(s).
2. **Set up a Certificate Authority (CA)** on the server.
3. **Configure `sshd`** to trust the CA:
   - Add `TrustedUserCAKeys`
   - (Optional) Add `AuthorizedPrincipalsFile`
4. **Sign client public keys** using the CA private key.
5. **Deploy signed certificates** to clients.
6. **Disable password authentication** and enforce certificate-based login.
7. **Verify SSH access** using the signed certificate.
8. **Handle multiple clients** if required.
9. **Optional:** Implement certificate revocation.

> ⚠️ OpenSSH **does not** use X.509 TLS certificates.  
> We’re using OpenSSH’s **native SSH certificates** via `ssh-keygen -s`.

---

## **📦 Repository Structure**

```

.
├── server\_setup\_ca.sh            # Script to create CA, configure sshd
├── issue\_user\_cert.sh            # Script to sign public keys into SSH certs
├── ssh-auth-cert-workflow\.mermaid  # Mermaid diagram source
├── ssh-auth-cert-workflow\.png      # PNG fallback of workflow
├── exercise.pdf                  # Original exercise instructions
└── README.md                     # This guide

````

---

## **📊 SSH Certificate Authentication Workflow**

### **Rendered Mermaid Diagram**

```mermaid
flowchart TD
    subgraph SERVER[Server: First Setup]
        A1[Generate SSH CA Key Pair → /etc/ssh/ssh_user_ca] --> A2[Configure /etc/ssh/sshd_config]
        A2 --> A3[Add TrustedUserCAKeys to sshd_config]
        A3 --> A4[Reload sshd safely]
    end

    subgraph CLIENT1[Client: First Setup]
        B1[Generate User SSH Key Pair → id_ed25519 / id_ed25519.pub]
    end

    subgraph SIGNING[Sign Certificates]
        C1[Server: Get User Public Key → /tmp/student.pub]
        C2[Server: Sign Public Key using CA] --> C3[Output id_ed25519-cert.pub]
        C3 --> C4[Send Certificate Back to Client]
    end

    subgraph DEPLOY[Deploy & Test]
        D1[Client: Install id_ed25519-cert.pub into ~/.ssh/]
        D2[Client: chmod 600 ~/.ssh/id_ed25519-cert.pub]
        D3[Client: Test SSH Login → ssh -i ~/.ssh/id_ed25519 student@server]
    end

    subgraph OPTIONAL[Optional Enhancements]
        E1[Disable Password Authentication on Server]
        E2[Add ~/.ssh/authorized_principals for each user]
        E3[Support Multiple Clients / Principals]
        E4[Implement Certificate Revocation if needed]
    end

    SERVER --> C1
    CLIENT1 --> C1
    C4 --> D1
    D3 --> OPTIONAL
````

---

### **PNG Fallback**

For offline viewing or non-Mermaid environments:

![SSH Authentication Workflow](./ssh-auth-cert-workflow.png)

---

## **⚙️ Prerequisites**

### **On Server**

* Linux with **OpenSSH ≥ 8.2**
* Root or `sudo`
* Port `22` open for SSH

### **On Client**

* Linux/macOS/WSL
* OpenSSH ≥ 8.2
* Basic shell tools (`ssh`, `scp`)

---

## **🚀 Setup Instructions**

### **Step 1 — Setup CA & Configure Server**

```bash
sudo chmod +x server_setup_ca.sh
sudo ./server_setup_ca.sh --use-principals
```

* Generates CA private/public keys under `/etc/ssh/`
* Configures `sshd_config` to trust the CA
* Optionally sets up `AuthorizedPrincipalsFile`
* Reloads `sshd`

---

### **Step 2 — Generate SSH Key Pair on Client**

```bash
ssh-keygen -t ed25519 -C "student@lab" -f ~/.ssh/id_ed25519 -N ''
scp ~/.ssh/id_ed25519.pub student@SERVER:/tmp/student.pub
```

---

### **Step 3 — Sign the Public Key on Server**

```bash
sudo ./issue_user_cert.sh \
    --pub /tmp/student.pub \
    --principal student \
    --valid +3d
```

* Produces `/tmp/student-cert.pub`
* Send cert back to client:

```bash
scp /tmp/student-cert.pub student@CLIENT:~/.ssh/id_ed25519-cert.pub
```

---

### **Step 4 — Configure Principals (Optional)**

```bash
mkdir -p ~/.ssh && chmod 700 ~/.ssh
echo "student" > ~/.ssh/authorized_principals
chmod 600 ~/.ssh/authorized_principals
```

---

### **Step 5 — Disable Password Authentication**

```bash
sudo sed -i 's/^#\?PasswordAuthentication.*/PasswordAuthentication no/' /etc/ssh/sshd_config
sudo sed -i 's/^#\?KbdInteractiveAuthentication.*/KbdInteractiveAuthentication no/' /etc/ssh/sshd_config
sudo systemctl reload ssh
```

---

### **Step 6 — Test Certificate-Based Login**

```bash
ssh -i ~/.ssh/id_ed25519 student@SERVER_IP
```

Enable debug mode if needed:

```bash
ssh -vvv -i ~/.ssh/id_ed25519 student@SERVER_IP
```

---

## **🔄 Multiple Clients**

```bash
sudo ./issue_user_cert.sh \
    --dir /tmp/pubkeys \
    --principal "student,devops" \
    --valid +1w
```

---

## **❌ Certificate Revocation (Optional)**

```bash
ssh-keygen -k -f /etc/ssh/revoked_keys
ssh-keygen -k -f /etc/ssh/revoked_keys student-cert.pub
echo "RevokedKeys /etc/ssh/revoked_keys" | sudo tee -a /etc/ssh/sshd_config
sudo systemctl reload ssh
```

---

## **🧩 Verification Checklist**

| Requirement                  | Status |
| ---------------------------- | ------ |
| Generate CA key              | ✅      |
| Configure server to trust CA | ✅      |
| Generate client key pair     | ✅      |
| Sign client key              | ✅      |
| Deploy signed cert to client | ✅      |
| Disable password auth        | ✅      |
| Verify SSH login             | ✅      |
| Multi-client support         | ✅      |
| Revocation mechanism         | ✅      |

---

## **📚 References**

* [OpenSSH Certificates](https://man.openbsd.org/ssh-keygen#CERTIFICATES)
* [TrustedUserCAKeys](https://man.openbsd.org/sshd_config#TrustedUserCAKeys)
* [AuthorizedPrincipalsFile](https://man.openbsd.org/sshd_config#AuthorizedPrincipalsFile)

---

## **🎯 Summary**

* **server\_setup\_ca.sh** → Creates CA + configures server.
* **issue\_user\_cert.sh** → Signs public keys into SSH certificates.
* Fully automates **SSH certificate-based authentication**.
* Includes integrated workflow diagram for reporting or presentation.

```

---

This README is now **self-contained**, **exercise-compliant**, and **presentation-ready**.

```

