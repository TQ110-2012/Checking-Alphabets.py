print("This program will check alphabets.")
character = input("Enter a character: ").lower()  
alphabets = ["a", "b", "c", "d", "e", "f", "g",
             "h", "i", "j", "k", "l", "m", "n", "o", "p",
             "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
ALPHABET = ["A", "B", "C", "D", "E", "F", "G",
            "H", "I", "J", "K", "L", "M", "N", "O", "P",
            "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]

if character in alphabets or character.upper() in ALPHABET:
    print("This character is an alphabet.")
else:
    print("This is not an alphabet.")