with open("input.txt", "w") as f:
    f.write("Hello, this is the first line.\n")
    f.write("Here is the second line.\n")
    f.write("Python programming is fun.\n")
    f.write("This is the fourth line.\n")
    f.write("Finally, this is the fifth line.\n")

with open("input.txt", "r") as f:
    content = f.read()
word_count = len(content.split())

content_upper = content.upper()

with open("output.txt", "w") as f:
    f.write(content_upper)
    f.write(f"\nWord count: {word_count}\n")

print("output.txt has been created successfully!")