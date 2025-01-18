from collections import Counter

# Read input from input.txt
with open('input.txt', 'r') as file:
    data = file.readlines()

# Parse the two lists of numbers from the file
left_list = []
right_list = []

for line in data:
    if line.strip():  # Skip empty lines
        left, right = map(int, line.split())
        left_list.append(left)
        right_list.append(right)

# Count occurrences in the right list
right_count = Counter(right_list)

# Calculate the similarity score
similarity_score = sum(number * right_count.get(number, 0) for number in left_list)

print("Similarity Score:", similarity_score)
