<?php
// xss_lab.php
$example = $_GET['example'] ?? '1';
$input   = isset($_GET['input']) ? urldecode($_GET['input']) : '';
$params  = $_GET['param'] ?? [];

// No explicit Content-Type header so the page can render HTML tags
?>
<!DOCTYPE html>
<html>
<head>
  <title>XSS Lab - Example <?= htmlspecialchars($example) ?></title>
  <style>
    body { font-family: Arial, sans-serif; margin: 20px; }
    h1 { color: #333; }
    .nav { margin-bottom: 20px; }
    .nav a { margin-right: 10px; }
    .output { border: 1px solid #ddd; padding: 10px; margin: 10px 0; background-color: #f9f9f9; }
    .code { background-color: #eee; padding: 10px; font-family: monospace; }
    .hint { color: #666; font-style: italic; }
  </style>
</head>
<body>
  <h1>OWASP XSS Lab - Example <?= htmlspecialchars($example) ?></h1>
  
  <div class="nav">
    <a href="?example=1">Example 1</a>
    <a href="?example=2">Example 2</a>
    <a href="?example=3">Example 3</a>
    <a href="?example=4">Example 4</a>
    <a href="?example=5">Example 5</a>
    <a href="?example=6">Example 6</a>
    <a href="?example=7">Example 7</a>
  </div>

<?php
switch ($example) {

  // --------------------------------------------------------------------------
  case '1': // Basic reflected XSS
    echo "<h2>Basic Reflected XSS</h2>";
    echo "<p>This example directly inserts user input into the page with no sanitization.</p>";
    echo "<div class='code'>echo \"Welcome \" . \$input . \"!\";</div>";

    echo "<form action='' method='GET'>
            <input type='hidden' name='example' value='1'>
            <label>Your name: </label>
            <input type='text' name='input' value='" . htmlspecialchars($input, ENT_QUOTES) . "'>
            <input type='submit' value='Submit'>
          </form>";

    echo "<div class='output'>Welcome " . $input . "!</div>";

    echo "<div class='hint'>Try: &lt;script&gt;alert('XSS')&lt;/script&gt;</div>";
    break;

  // --------------------------------------------------------------------------
  case '2': // DOM Manipulation Attack
    echo "<h2>DOM Manipulation Attack</h2>";
    echo "<p>This example allows an attacker to insert JavaScript that can manipulate the DOM.</p>";
    echo "<div class='code'>echo \$input;<br>echo '&lt;br&gt;&lt;a id=\"malLink\" href=\"https://example.com\"&gt;Download Link&lt;/a&gt;';</div>";

    echo "<form action='' method='GET'>
            <input type='hidden' name='example' value='2'>
            <label>Custom HTML: </label>
            <input type='text' name='input' value='" . htmlspecialchars($input, ENT_QUOTES) . "' size='50'>
            <input type='submit' value='Submit'>
          </form>";

    echo "<div class='output'>";
    // Directly echo unsanitized input
    echo $input;
    echo '<br><a id="malLink" href="https://example.com">Download Link</a>';
    echo "</div>";

    echo "<div class='hint'>Try: &lt;script&gt;alert('XSS-2');&lt;/script&gt; or &lt;img src=x onerror=alert('XSS-2')&gt;</div>";
    break;

  // --------------------------------------------------------------------------
  case '3': // Attribute Injection
    echo "<h2>Attribute Injection</h2>";
    echo "<p>This example places user input directly into an HTML attribute.</p>";
    echo "<div class='code'>echo '&lt;input type=\"text\" value=\"' . \$input . '\" id=\"focus-field\"&gt;';</div>";

    echo "<form action='' method='GET'>
            <input type='hidden' name='example' value='3'>
            <label>Default value: </label>
            <input type='text' name='input' value='" . htmlspecialchars($input, ENT_QUOTES) . "' size='50'>
            <input type='submit' value='Submit'>
          </form>";

    echo "<div class='output' id='output-container'>";
    // Inject user input into the value attribute directly
    echo '<input type="text" value="' . $input . '" id="focus-field">';
    echo "</div>";

    echo "<div class='hint'>Try: \" onmouseover=\"alert('XSS-3')\" x=\"</div>";

    // (Optional) Simulate mouseover event
    if (!empty($input)) {
      echo "<script>
              var field = document.getElementById('focus-field');
              if (field) {
                var event = new Event('mouseover');
                field.dispatchEvent(event);
              }
            </script>";
    }
    break;

  // --------------------------------------------------------------------------
  case '4': // Simple Script Filter Bypass
    echo "<h2>Simple Script Filter Bypass</h2>";
    echo "<p>This example attempts to filter out &lt;script&gt; tags but can be bypassed.</p>";

    // Naive filter: remove literal <script> (case-insensitive)
    $filtered = preg_replace('/<script>/i', '', $input);

    echo "<form action='' method='GET'>
            <input type='hidden' name='example' value='4'>
            <label>Your input: </label>
            <input type='text' name='input' value='" . htmlspecialchars($input, ENT_QUOTES) . "' size='50'>
            <input type='submit' value='Submit'>
            </form>";

    // Put the result into a container so we can re-parse any script tags
    echo "<div class='output' id='output-container'>Filtered output: " . $filtered . "</div>";

    echo "<div class='hint'>Try: &lt;scr&lt;script&gt;ipt&gt;alert('XSS-4')&lt;/script&gt; or &lt;ScRiPt&gt;alert('XSS-4')&lt;/ScRiPt&gt;</div>";

    echo "<div class='code'>
            \$filtered = preg_replace('/<script>/i', '', \$input);<br>
            echo \"Filtered output: \" . \$filtered;
          </div>";

    // Re-run any <script> tags that remain after naive filtering
    ?>
    <script>
      function executeScripts(container) {
        var scripts = container.getElementsByTagName('script');
        for (var i = 0; i < scripts.length; i++) {
          var newScript = document.createElement('script');
          if (scripts[i].src) {
            newScript.src = scripts[i].src;
          } else {
            newScript.text = scripts[i].innerHTML;
          }
          document.body.appendChild(newScript);
        }
      }
      var container = document.getElementById('output-container');
      if (container) { executeScripts(container); }
    </script>
    <?php
    break;

  // --------------------------------------------------------------------------
  case '5': // HTML Encoding Bypass
    echo "<h2>HTML Encoding Bypass</h2>";
    echo "<p>This example attempts to filter potentially dangerous inputs using HTML entity encoding but misses some cases.</p>";

    $dangerousPatterns = ['javascript:', 'alert(', 'onerror=', 'onload='];
    $filtered = $input;
    foreach ($dangerousPatterns as $pattern) {
      $filtered = str_replace($pattern, htmlentities($pattern), $filtered);
    }

    echo "<div class='code'>
            \$dangerousPatterns = ['javascript:', 'alert(', 'onerror=', 'onload='];<br>
            \$filtered = \$input;<br>
            foreach (\$dangerousPatterns as \$pattern) {<br>
              &nbsp;&nbsp;\$filtered = str_replace(\$pattern, htmlentities(\$pattern), \$filtered);<br>
            }<br>
            echo \"Partially filtered output: \" . \$filtered;
          </div>";

    echo "<form action='' method='GET'>
            <input type='hidden' name='example' value='5'>
            <label>Your input: </label>
            <input type='text' name='input' value='" . htmlspecialchars($input, ENT_QUOTES) . "' size='50'>
            <input type='submit' value='Submit'>
          </form>";

    echo "<div class='output'>Partially filtered output: " . $filtered . "</div>";

    echo "<div class='hint'>Try: &lt;img src='x' onerror=\"&#97;lert('XSS-5')\"&gt;</div>";
    break;

  // --------------------------------------------------------------------------
  case '6': // External Script Bypass
    echo "<h2>External Script Bypass</h2>";
    echo "<p>This example tries to prevent loading external scripts but has a bypassable filter.</p>";

    // Only blocks standard external scripts ending in .js
    $re = "/<script\\s+src=\".*\\.js\"/i";
    $isBlocked = preg_match($re, $input);

    echo "<div class='code'>
            \$re = \"/<script\\s+src=\\\".*\\.js\\\"/i\";  // intentionally bypassable<br>
            if (preg_match(\$re, \$input)) {<br>
              &nbsp;&nbsp;echo \"Filtered\";<br>
            } else {<br>
              &nbsp;&nbsp;echo \"Welcome \" . \$input . \"!\";<br>
            }
          </div>";

    echo "<form action='' method='GET'>
            <input type='hidden' name='example' value='6'>
            <label>Your input: </label>
            <input type='text' name='input' value='" . htmlspecialchars($input, ENT_QUOTES) . "' size='50'>
            <input type='submit' value='Submit'>
          </form>";

    echo "<div class='output' id='output-container'>";
    if ($isBlocked) {
      echo "Filtered";
    } else {
      echo "Welcome " . $input . "!";
    }
    echo "</div>";

    echo "<div class='hint'>Try: &lt;script src=\"attacker/xss.js\"&gt;&lt;/script&gt; or &lt;SCRIPT SRC=data:text/javascript,alert('XSS-6')&gt;&lt;/SCRIPT&gt;</div>";

    // Re-run script tags
    ?>
    <script>
      function executeScripts(container) {
        var scripts = container.getElementsByTagName('script');
        for (var i = 0; i < scripts.length; i++) {
          var newScript = document.createElement('script');
          if (scripts[i].src) {
            newScript.src = scripts[i].src;
          } else {
            newScript.text = scripts[i].innerHTML;
          }
          document.body.appendChild(newScript);
        }
      }
      var container = document.getElementById('output-container');
      if (container) { executeScripts(container); }
    </script>
    <?php
    break;

  // --------------------------------------------------------------------------
  case '7': // HTTP Parameter Pollution
    echo "<h2>HTTP Parameter Pollution</h2>";
    echo "<p>This example demonstrates HTTP Parameter Pollution by combining multiple parameters with the same name.</p>";

    echo "<div class='code'>
            if (is_array(\$params)) {<br>
              &nbsp;&nbsp;\$combined = implode('', \$params);<br>
              &nbsp;&nbsp;echo \$combined;<br>
            } else {<br>
              &nbsp;&nbsp;echo \$input;<br>
            }
          </div>";

    echo "<p>Example: ?example=7&param[]=Hello&param[]=World</p>";

    echo "<form action='' method='GET'>
            <input type='hidden' name='example' value='7'>
            <label>Parameter 1: </label>
            <input type='text' name='param[]' value='" . (isset($params[0]) ? htmlspecialchars($params[0], ENT_QUOTES) : '') . "'><br>
            <label>Parameter 2: </label>
            <input type='text' name='param[]' value='" . (isset($params[1]) ? htmlspecialchars($params[1], ENT_QUOTES) : '') . "'><br>
            <input type='submit' value='Submit'>
          </form>";

    echo "<div class='output'>";
    if (is_array($params)) {
      $combined = implode('', $params);
      echo $combined;
    } else {
      echo $input; // Fallback
    }
    echo "</div>";

    echo "<div class='hint'>Try: First param: Hello, Second param: &lt;script&gt;alert('XSS-7')&lt;/script&gt;</div>";
    break;

  // --------------------------------------------------------------------------
  default:
    echo "<h2>Invalid Example</h2>";
    echo "<p>Please select an example from the navigation above.</p>";
    break;
}
?>

  <div style="margin-top: 20px; padding: 10px; background-color: #eef; border: 1px solid #ccf;">
    <h3>How to Test</h3>
    <p>Each example has different vulnerabilities. Use the hints to guide you, or try your own payloads.</p>
    <p>A successful XSS attack typically triggers a JavaScript alert like 'XSS' (or 'XSS-#') when executed.</p>
  </div>
</body>
</html>
