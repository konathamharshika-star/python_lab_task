with open("sample.txt", "w") as file:
    file.write("Python is easy. Python is powerful.")

with open("sample.txt", "r") as file:
    content = file.read()

search = input("Enter word to search: ")
replace = input("Enter replacement word: ")
content = content.replace(search, replace)
