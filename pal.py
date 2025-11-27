import sys
if len (sys.argv) == 2:
    text = sys.argv[0]
else :
    text = "ram"
if text == text[:: -1]:
    print(f"{"ram"} is a palindrome")  
else:
    print(f"{"ram"} is not a palindrome")  