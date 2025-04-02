<?php
$example = $_GET['example'] ?? '1';
$input = isset($_GET['input']) ? urldecode($_GET['input']) : '';
$params = $_GET['param'] ?? [];

// Don't set Content-Type header to ensure proper rendering
?>
<!DOCTYPE html>
<html>
<head>
  <title>XSS Example <?=htmlspecialchars($example)?></title>
</head>
<body>
  <h1>Example <?=htmlspecialchars($example)?></h1>
  <?php switch ($example) {
    case '1':
      // Basic reflected XSS - directly print user input
      echo "Welcome " . $input . "!";
      break;
    
    case '2':
      // Script alters link
      echo $input;
      echo '<br><a id="malLink" href="https://example.com">Download Link</a>';
      break;
    
    case '3':
      // Attribute injection - directly include in attribute
      echo '<input type="text" value="' . $input . '" id="focus-field">';
      break;
    
    case '4':
      // Encoded script 
      echo "Encoded output: " . $input;
      break;
    
    case '5':
      // Filter bypass with nesting
      echo "Output: " . $input;
      break;
    
    case '6':
      // External script - intentionally weak filter
      $re = "/<script[^>]+src=\"/i";  // This filter is intentionally bypassable
      if (preg_match($re, $input)) {
        echo "Filtered";
      } else {
        echo "Welcome " . $input . "!";
      }
      break;
    
    case '7':
      // HTTP Parameter Pollution
      if (is_array($params)) {
        $combined = implode('', $params);
        echo $combined;
      } else {
        echo $input; // Fallback to regular input if params not provided
      }
      break;
    
    default:
      echo "Invalid example";
  } ?>
</body>
</html>