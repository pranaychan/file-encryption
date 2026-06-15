fileName = input("Enter file name: ")

encryptionModule = {
    "a" : "f", "b" : "q", "c" : "i", "d" : "j", "e" : "x", "f" : "o",
    "g" : "m", "h" : "r", "i" : "t", "j" : "b", "k" : "c", "l" : "p",
    "m" : "h", "n" : "l", "o" : "u", "p" : "w", "q" : "z", "r" : "y",
    "s" : "g", "t" : "a", "u" : "k", "v" : "x", "w" : "s", "x" : "d",
    "y" : "n", "z" : "e"      
}

with open(f"{fileName}.txt", "r") as file:
    content = file.read()
    newContent = ""
    for i in content:
        if i in encryptionModule:
            newContent += encryptionModule[i.lower()]
        else:
            newContent += i

with open(f"{fileName}Encrypted.txt", "w") as newFile:
    newFile.write(newContent)
