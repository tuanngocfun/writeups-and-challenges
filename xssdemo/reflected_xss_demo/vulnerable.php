<?php
// vulnerable.php
// Set a JavaScript-accessible cookie
setcookie("session", "phpsessionid_value_abc123"); // No HttpOnly, so JS can read it
$name = isset($_GET['name']) ? $_GET['name'] : '';
?>
<html>
<head>
    <title>Welcome</title>
</head>
<body>
    <!-- Vulnerable: Directly printing user input without encoding -->
    <h1>Welcome <?php echo $name; ?></h1>
</body>
</html>
