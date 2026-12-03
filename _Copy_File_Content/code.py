with open("source.txt", "w") as file:
    file.write("Welcome to Python Programming")

with open("source.txt", "r") as file:
    content = file.read()

with open("destination.txt", "w") as file:
    file.write(content)
print("File copied successfully.")
