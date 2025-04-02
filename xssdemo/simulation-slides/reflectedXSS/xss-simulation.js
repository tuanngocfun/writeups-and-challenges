// xss-simulation.js

// This function simulates an XSS attack by creating a fake alert dialog.
function simulateXSSAttack() {
    // Create overlay
    const overlay = document.createElement('div');
    overlay.style.position = 'fixed';
    overlay.style.top = '0';
    overlay.style.left = '0';
    overlay.style.width = '100%';
    overlay.style.height = '100%';
    overlay.style.backgroundColor = 'rgba(0, 0, 0, 0.5)';
    overlay.style.zIndex = '9999';
    overlay.style.display = 'flex';
    overlay.style.justifyContent = 'center';
    overlay.style.alignItems = 'center';
    
    // Create alert box
    const alertBox = document.createElement('div');
    alertBox.style.backgroundColor = 'white';
    alertBox.style.padding = '20px';
    alertBox.style.borderRadius = '5px';
    alertBox.style.maxWidth = '400px';
    alertBox.style.boxShadow = '0 0 10px rgba(0, 0, 0, 0.3)';
    
    // Logo
    const logo = document.createElement('div');
    logo.style.display = 'flex';
    logo.style.alignItems = 'center';
    logo.style.marginBottom = '10px';
    
    const chromeLogo = document.createElement('div');
    chromeLogo.style.width = '32px';
    chromeLogo.style.height = '32px';
    chromeLogo.style.borderRadius = '50%';
    chromeLogo.style.backgroundColor = '#4285F4';
    chromeLogo.style.marginRight = '10px';
    
    // Text content
    const text = document.createElement('div');
    text.innerHTML = '<div style="font-weight: bold; margin-bottom: 15px;">The page at safebank.com says:</div>';
    text.innerHTML += '<div style="margin-bottom: 20px;">doEvil!</div>';
    
    // OK button
    const buttonContainer = document.createElement('div');
    buttonContainer.style.textAlign = 'right';
    
    const okButton = document.createElement('button');
    okButton.innerText = 'OK';
    okButton.style.padding = '5px 20px';
    okButton.style.backgroundColor = '#4285F4';
    okButton.style.color = 'white';
    okButton.style.border = 'none';
    okButton.style.borderRadius = '3px';
    okButton.style.cursor = 'pointer';
    
    okButton.addEventListener('click', function() {
        document.body.removeChild(overlay);
    });
    
    logo.appendChild(chromeLogo);
    buttonContainer.appendChild(okButton);
    alertBox.appendChild(logo);
    alertBox.appendChild(text);
    alertBox.appendChild(buttonContainer);
    overlay.appendChild(alertBox);
    
    document.body.appendChild(overlay);
}

// To trigger the simulation, you can call simulateXSSAttack() via an injected script.
// Example URL: search.php?query=<script>simulateXSSAttack()</script>
