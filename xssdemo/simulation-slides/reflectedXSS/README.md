# Reflected XSS Attack Simulation Demo Setup

This guide walks you through setting up a complete demonstration of a **Reflected Cross-Site Scripting (XSS)** attack. The simulation includes a vulnerable web application, phishing email simulation, and a step-by-step HTML-based demo.

---

## 📁 Project Structure

```
xss-demo/
├── search.php                # Vulnerable PHP search page
├── reflected-xss-demo.html  # HTML explanation of the attack flow
├── xss-simulation.js        # JavaScript for simulating the fake alert
└── xss-simulation.html      # Full interactive simulation with email + browser view
```

---

## 🛠️ Requirements

- PHP installed (version 7.x or 8.x)
- A modern browser (Chrome, Firefox, Edge)

---

## 🚀 Setup Instructions

### Step 1: Create the Project Folder

```bash
mkdir xss-demo
cd xss-demo
```

### Step 2: Add the Project Files

Create the following files inside `xss-demo/`:

- **`search.php`**

  - Vulnerable page that reflects the `query` parameter

- **`reflected-xss-demo.html`**

  - Explanation walkthrough of how reflected XSS works

- **`xss-simulation.js`**

  - Contains the simulated `doEvil()` JavaScript function

- **`xss-simulation.html`**

  - Visual simulation showing phishing email, fake bank website, and fake browser alert

👉 Full content for each file is available in your project documentation.

---

## ⚙️ Running the Local Server

Use PHP's built-in development server to host your project locally.

### Step 3: Start Localhost

```bash
php -S localhost:8000
```

Leave this terminal open. PHP is now serving files from the `xss-demo` folder.

---

## 🔬 Testing the Simulation

### 1. Open your browser and navigate to:

- [http://localhost:8000/search.php](http://localhost:8000/search.php)

Then test the payload:

```
http://localhost:8000/search.php?query=<script>simulateXSSAttack()</script>
```

> You must include the `xss-simulation.js` via a `<script src="xss-simulation.js"></script>` line if using external JS. Otherwise, define `simulateXSSAttack()` inline.

### 2. Walk Through the Explanation

- [http://localhost:8000/reflected-xss-demo.html](http://localhost:8000/reflected-xss-demo.html)

### 3. Run the Full Simulation

- [http://localhost:8000/xss-simulation.html](http://localhost:8000/xss-simulation.html)

Click the simulated phishing link to see the browser flow.

---

## ✅ What This Demonstrates

- How user input reflected in HTML without sanitization can execute JavaScript.
- How attackers trick users using phishing emails.
- What a fake alert and DOM manipulation might look like.
- How this all happens *client-side* and can bypass many traditional server-side logs.

---

## 🔒 Prevention Best Practices

- **Escape output** using `htmlspecialchars()` in PHP
- Use a strong **Content Security Policy (CSP)**
- Validate and sanitize all user input
- Set cookies with the `HttpOnly` flag
- Use modern frameworks with built-in XSS protection

---

## 📚 Bonus Tips

- Use browser DevTools (F12) to inspect the DOM and console output
- Show how the browser interprets injected `<script>` tags
- Compare output with/without proper encoding to show the fix

---

## 🧑‍🏫 Presentation Flow

1. Open `xss-simulation.html`
2. Click the phishing link → go to fake SafeBank site
3. Click "Search" to see the alert box
4. Explain the server logic using `reflected-xss-demo.html`
5. Run `search.php?query=<script>alert('XSS')</script>` live

---

## ✅ That's it!

You now have a complete reflected XSS simulation toolkit ready to impress in any presentation or red team exercise!

