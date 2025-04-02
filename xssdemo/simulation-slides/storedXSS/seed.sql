USE xss_demo;

DROP TABLE IF EXISTS questions;

CREATE TABLE questions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  content TEXT NOT NULL
);

INSERT INTO questions (content) VALUES
  ('What is the meaning of life?'),
  ('<script>alert("XSS Attack #1")</script>'),
  ('Can someone explain recursion?'),
  ('<img src=x onerror=alert("XSS Image")>'),
  ('How do I center a div in CSS?'),
  ('<script src="doevil.js"></script><script>doEvil()</script>'),
  ('What is 2 + 2?'),
  ('Why is PHP still used?'),
  ('<svg onload=alert("SVG XSS")>'),
  ('Is AI going to take over the world?');
