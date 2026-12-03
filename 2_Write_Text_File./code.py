# Write text into a file
file = open("output.txt", "w")

text = input("Enter text: ")

file.write(text)

file.close()

print("Text written successfully.")
