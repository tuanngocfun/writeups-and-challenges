<?php
$connection = mysqli_connect("db", "user", "pass", "xss_demo"); // use "localhost" if running without Docker

if (!$connection) {
    die("Connection failed: " . mysqli_connect_error());
}
?>
