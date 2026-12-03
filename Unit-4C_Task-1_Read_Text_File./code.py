# Create a file and write some text
with open("sample.txt", "w") as file:
    file.write("Welcome to Python Programming")

# Read the file
with open("sample.txt", "r") as file:
    content = file.read()

# Display the content
print("File Content:")
print(content)
