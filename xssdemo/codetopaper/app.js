const express = require('express');
const app = express();
const port = 3000;

/**
 * Helper function to safely escape HTML only when displaying
 * user input in <code> or <pre> blocks (to avoid messing up the page).
 * This is not used for the actual vulnerable scenarios,
 * it’s only for rendering the “Input Received” line safely.
 */
function escapeHtml(unsafe) {
  if (!unsafe) return '';
  return unsafe
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}

// ---------------------
//      Index Page
// ---------------------
app.get('/', (req, res) => {
  res.send(`
<!DOCTYPE html><html>
<head>
  <meta charset="utf-8">
  <title>XSS Lab - Image Scenarios</title>
  <style>
    body { font-family: sans-serif; line-height: 1.6; }
    code { background-color: #f0f0f0; padding: 2px 5px; border: 1px solid #ccc; border-radius: 3px; font-family: monospace; }
    pre { background-color: #eee; padding: 15px; border-radius: 5px; border: 1px solid #ccc; overflow-x: auto; }
    .scenario { border: 1px solid #ddd; padding: 15px; margin-bottom: 20px; border-radius: 5px; }
    h2 { border-bottom: 1px solid #eee; padding-bottom: 5px; }
    .vulnerable { border-left: 5px solid red; }
    .safe { border-left: 5px solid green; }
    .payload { color: blue; font-weight: bold; }
  </style>
</head>
<body>
  <h1>XSS Lab: Simulating Image Scenarios</h1>
  <p>This lab simulates three JavaScript code examples regarding XSS vulnerabilities and <code>encodeURI()</code>.</p>
  <p>Use the links below or add <code>?input=YOUR_PAYLOAD</code> to the URL.</p>

  <!-- Scenario 1 -->
  <div class="scenario vulnerable">
    <h2>Scenario 1: Vulnerable (Unfiltered, Double Quotes)</h2>
    <p>Code:</p>
    <pre><code>document.write('&lt;img src="https://ad.com/?referrer=' + attacker_controlled + '"&gt;');</code></pre>
    <p><strong>Try Payload:</strong> <code class="payload">test"&gt;&lt;script&gt;alert('XSS Scenario 1!')&lt;/script&gt;</code></p>
    <p><a href="/scenario1?input=test%22%3E%3Cscript%3Ealert('XSS%20Scenario%201!')%3C/script%3E" target="_blank">Test Scenario 1</a></p>
  </div>

  <!-- Scenario 2 -->
  <div class="scenario safe">
    <h2>Scenario 2: Not Vulnerable (encodeURI, Double Quotes)</h2>
    <p>Code:</p>
    <pre><code>document.write('&lt;img src="https://ad.com/?referrer=' + encodeURI(attacker_controlled) + '"&gt;');</code></pre>
    <p><strong>Try Payload:</strong> <code class="payload">test"&gt;&lt;script&gt;alert('XSS Scenario 2?')&lt;/script&gt;</code></p>
    <p><a href="/scenario2?input=test%22%3E%3Cscript%3Ealert('XSS%20Scenario%202?')%3C/script%3E" target="_blank">Test Scenario 2</a></p>
  </div>

  <!-- Scenario 3 -->
<div class="scenario vulnerable">
  <h2>Scenario 3: Vulnerable (encodeURI, Single Quotes)</h2>
  <p>Code:</p>
  <pre><code>document.write("&lt;img src='https://ad.com/?referrer=" + encodeURI(attacker_controlled) + "'&gt;");</code></pre>

  <!-- NEW recommended payload with no space, only a slash -->
  <p><strong>Try Payload:</strong>
     <code class="payload">test'/test'/onerror='alert(1)'x='</code>
  </p>

  <!-- Make sure to URL-encode the single quotes in the actual href -->
  <p>
    <a href="/scenario3?input=test'/onerror='alert(1)'x='"
       target="_blank">
      Test Scenario 3
    </a>
  </p>
</div>


  <hr>
  <p><strong>Reminder:</strong> Check <code>server.js</code> and inspect the HTML/console in your browser.</p>
</body>
</html>
  `);
});

// ---------------------
// Scenario 1: Vulnerable, Unfiltered
// ---------------------
app.get('/scenario1', (req, res) => {
  const userInput = req.query.input || '';
  res.send(`<!DOCTYPE html><html>
<head>
  <meta charset="utf-8">
  <title>Scenario 1: Vulnerable</title>
  <style>
    body { font-family: sans-serif; line-height: 1.6; }
    code { background-color: #f0f0f0; padding: 2px 5px; border: 1px solid #ccc; border-radius: 3px; font-family: monospace; }
    pre { background-color: #eee; padding: 15px; border-radius: 5px; border: 1px solid #ccc; overflow-x: auto; }
    .success-indicator { display: none; margin: 15px; padding: 10px; background-color: #ffdddd; border: 2px solid red; border-radius: 5px; }
  </style>
</head>
<body>
  <h1>Scenario 1: Vulnerable (Unfiltered, Double Quotes)</h1>
  <p>Input Received: <code>${escapeHtml(userInput)}</code></p>
  <p>Executing code:</p>
  <pre><code>document.write('&lt;img src="https://ad.com/?referrer=' + attacker_controlled + '"&gt;');</code></pre>
  <hr>
  <div id="successMessage" class="success-indicator">
    <h3>XSS Detected! ✓</h3>
    <p>Exploit successful due to unsanitized input.</p>
  </div>
  <p>Result:</p>
  <script>
    var params = new URLSearchParams(window.location.search);
    var attacker_controlled = params.get('input') || '';
    var originalAlert = window.alert;
    window.alert = function(message) {
      originalAlert(message);
      document.getElementById('successMessage').style.display = 'block';
    };
    // This line is intentionally unfiltered:
    document.write('<img src="https://ad.com/?referrer=' + attacker_controlled + '">');
  </script>
  <hr>
  <p><a href="/">Back to Home</a></p>
</body>
</html>`);
});

// ---------------------
// Scenario 2: Not Vulnerable (encodeURI, Double Quotes)
// ---------------------
app.get('/scenario2', (req, res) => {
  const userInput = req.query.input || '';
  res.send(`<!DOCTYPE html><html>
<head>
  <meta charset="utf-8">
  <title>Scenario 2: Not Vulnerable</title>
  <style>
    body { font-family: sans-serif; line-height: 1.6; }
    code { background-color: #f0f0f0; padding: 2px 5px; border: 1px solid #ccc; border-radius: 3px; font-family: monospace; }
    pre { background-color: #eee; padding: 15px; border-radius: 5px; border: 1px solid #ccc; overflow-x: auto; }
    .success-indicator { display: none; margin: 15px; padding: 10px; background-color: #ffdddd; border: 2px solid red; border-radius: 5px; }
  </style>
</head>
<body>
  <h1>Scenario 2: Not Vulnerable (encodeURI, Double Quotes)</h1>
  <p>Input Received: <code>${escapeHtml(userInput)}</code></p>
  <p>Executing code:</p>
  <pre><code>document.write('&lt;img src="https://ad.com/?referrer=' + encodeURI(attacker_controlled) + '"&gt;');</code></pre>
  <hr>
  <div id="successMessage" class="success-indicator">
    <h3>XSS Detected! ✓</h3>
    <p>This should NOT happen if encodeURI is used properly.</p>
  </div>
  <p>Result:</p>
  <script>
    var params = new URLSearchParams(window.location.search);
    var attacker_controlled = params.get('input') || '';
    var originalAlert = window.alert;
    window.alert = function(message) {
      originalAlert(message);
      document.getElementById('successMessage').style.display = 'block';
    };
    // Using encodeURI with double quotes
    document.write('<img src="https://ad.com/?referrer=' + encodeURI(attacker_controlled) + '">');
  </script>
  <hr>
  <p><a href="/">Back to Home</a></p>
</body>
</html>`);
});

// ---------------------
// Scenario 3: Vulnerable (encodeURI, Single Quotes)
// ---------------------
app.get('/scenario3', (req, res) => {
  const userInput = req.query.input || '';
  res.send(`
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Scenario 3: Vulnerable (Single Quote)</title>
  <style>
    body { font-family: sans-serif; line-height: 1.6; }
    code { background-color: #f0f0f0; padding: 2px 5px; border: 1px solid #ccc; border-radius: 3px; font-family: monospace; }
    pre { background-color: #eee; padding: 15px; border-radius: 5px; border: 1px solid #ccc; overflow-x: auto; }
    .success-indicator { display: none; margin: 15px; padding: 10px; background-color: #ffdddd; border: 2px solid red; border-radius: 5px; }
  </style>
</head>
<body>
  <h1>Scenario 3: Vulnerable (encodeURI, Single Quotes)</h1>
  <p>Input Received: <code>${escapeHtml(userInput)}</code></p>
<p>Executing code:</p>

  <pre><code>document.write("&lt;img src='https://ad.com/?referrer=" + encodeURI(attacker_controlled) + "'&gt;");</code></pre>

  <hr>
  <div id="successMessage" class="success-indicator">
    <h3>XSS Detected! ✓</h3>
    <p>Exploit successful due to encodeURI not preventing attribute breakout.</p>
  </div>
  <p>Result:</p>

  <script>
    // Grab attacker-controlled input from ?input=...
    var params = new URLSearchParams(window.location.search);
    var attacker_controlled = params.get('input') || '';

    // Override alert to show a visual indicator
    var originalAlert = window.alert;
    window.alert = function(msg) {
      console.log('Alert triggered:', msg);
      originalAlert(msg);
      document.getElementById('successMessage').style.display = 'block';
    };

    // EXACT scenario from the paper:
    // Single quotes around src, but using encodeURI which does NOT encode the ' character.
    // This allows an attacker to break out of the src attribute by including ' in their payload.
    document.write("<img src='https://ad.com/?referrer=" + encodeURI(attacker_controlled) + "'>");
  </script>
  <hr>

  <p><a href="/">Back to Home</a></p>
</body>
</html>
  `);
});

// ---------------------
//  Start the server
// ---------------------
app.listen(port, () => {
  console.log(`XSS Image Scenario Lab server running at http://localhost:${port}`);
  console.log('Open the above URL in your browser to test the scenarios.');
});
