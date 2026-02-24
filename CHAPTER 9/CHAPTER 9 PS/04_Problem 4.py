word = "Donkey"

with open("donkeyy.txt", "r") as f:
    content = f.read()
content = content.replace(word, "######")
with open("donkeyy.txt", "w") as f:
    f.write(content)
