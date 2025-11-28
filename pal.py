import sys

if len(sys.argv) == 2:
    input_string = sys.argv[1]
    print("User provided string:")
else:
    input_string = "racecar"     
    print("No input provided — using default string:")


def is_palindrome(s):
    s = s.replace(" ", "").lower()
    return s == s[::-1]


result = is_palindrome(input_string)

print("\n----- PALINDROME CHECK -----")
print("Input String:", input_string)

if result:
    print("Result: It IS a palindrome ")
else:
    print("Result: It is NOT a palindrome ")
