with open("sample.txt", "w") as file:
    file.write("Welcome to Python\n")
    file.write("File Handling Program")

with open("sample.txt", "r") as file:
    content = file.read()

words = len(content.split())
lines = len(content.splitlines())
characters = len(content)
print("Number of Words:", words)
print("Number of Lines:", lines)
print("Number of Characters:", characters)
