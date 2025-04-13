<?php
// search.php - Vulnerable to Reflected XSS
$results = 0;
$search_term = "";

if (isset($_GET['query'])) {
    $search_term = $_GET['query'];
    // Simulate search functionality
    if (!empty($search_term)) {
        $results = rand(0, 100); // Random number of results for demonstration
    }
}
?>

<!DOCTYPE html>
<html>
<head>
    <title>SafeBank Search</title>
    <script src="xss-simulation.js"></script>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 20px;
        }
        .header {
            background-color: #f0f0f0;
            padding: 10px;
            margin-bottom: 20px;
        }
        .search-box {
            margin: 20px 0;
        }
        input[type="text"] {
            padding: 8px;
            width: 300px;
        }
        button {
            padding: 8px 15px;
            background-color: #4285f4;
            color: white;
            border: none;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>SafeBank Search</h1>
    </div>
    
    <div class="search-box">
        <form action="search.php" method="GET">
            <input type="text" name="query" value="<?php echo $search_term; ?>" placeholder="Search...">
            <button type="submit">Search</button>
        </form>
    </div>
    
    <?php if (isset($_GET['query'])) { ?>
        <div class="results-info">
            <?php echo "Your query " . $search_term . " returned " . $results . " results."; ?>
        </div>
        
        <!-- Search results would be displayed here -->
        <div class="search-results">
            <!-- Results content -->
        </div>
    <?php } ?>
</body>
</html>
