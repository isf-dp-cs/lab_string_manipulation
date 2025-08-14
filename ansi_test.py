# ansi_test.py

# ANSI codes
# TODO: add some more color codes!
yellow_background = "\u001b[43;1m"
green_background = "\u001b[42;1m"
reset = "\u001b[0m"

# color can be added using concatenation
print(yellow_background + "the sun is yellow" + reset)
# or you can use an f string
print(f"{green_background}grass is green{reset}")
print()

# TODO: print each line of the poem in a different color
print("roses are red")
print("violets are blue")
print("unexpected error")
print("on line 32")
print()


# TODO:
# Code a loop  that prints out
# every possible background color (0-255)


# TODO: edit the print statement so that each letter is formatted differently
word = "Different colored letters"
output = ""
for i in range(len(word)):
    output = output +  word[i] 

print(output)
print()



