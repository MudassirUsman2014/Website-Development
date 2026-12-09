# PART 1: Preview a set number of characters
n = int(input("How many characters to preview? "))
file = open("class-notes.txt", "r")
print(file.read(n))
file.close()

print()  # Blank line for cleaner output

# PART 2: Load all lines into a list and print with line numbers
file = open("class-notes.txt", "r")
lines = file.readlines()
file.close()

print("Total lines:", len(lines))
for i in range(len(lines)):
    print(i + 1, "->", lines[i].strip())

print()

# PART 3: Ask which subject to skip and filter lines
word = input("Skip lines starting with: ")
file = open("class-notes.txt", "r")
for line in file:
    if line.startswith(word):
        print("skip ->", line.strip())
    else:
        print("keep ->", line.strip())
file.close()

print()

# PART 4: Copy only the odd-numbered lines into a new file
file = open("class-notes.txt", "r")
lines = file.readlines()
file.close()

out = open("odd-lines.txt", "w")
for i in range(0, len(lines), 2):
    out.write(lines[i])
out.close()

print("Odd lines saved to odd-lines.txt")