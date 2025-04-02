function doEvil() {
    const popup = document.createElement('div');
    popup.style = 'position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);background:white;padding:20px;z-index:9999;border:1px solid black';
    popup.innerHTML = `
      <h3 style="color:red">⚠️ Bank Alert</h3>
      <p>Your session has expired. Please re-enter your credentials.</p>
      <input type="text" placeholder="Username"><br><br>
      <input type="password" placeholder="Password"><br><br>
      <button onclick="alert('Stolen!')">Login</button>
    `;
    document.body.appendChild(popup);
  }
  