<?php
include("config.php");

if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $question = htmlspecialchars($_POST['message'], ENT_QUOTES, 'UTF-8'); // ✅ SAFE
    $query = "INSERT INTO questions (content) VALUES ('$question')";
    mysqli_query($connection, $query);
}

$result = mysqli_query($connection, "SELECT * FROM questions");
?>

<!DOCTYPE html>
<html>
<head>
  <title>Stored XSS – Fixed</title>
</head>
<body>
  <h2>Safe Question Submission</h2>
  <form method="post">
    <textarea name="message" rows="4" cols="50" placeholder="Type something..."></textarea><br>
    <input type="submit" value="Submit">
  </form>

  <h2>Questions</h2>
  <?php while ($row = mysqli_fetch_assoc($result)) {
    echo "<div class='question'>{$row['content']}</div>";
  } ?>
</body>
</html>
