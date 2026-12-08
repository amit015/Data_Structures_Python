""" A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string s, return true if it is a palindrome, or false otherwise.

 

Example 1:

Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.
Example 2:

Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.
Example 3:

Input: s = " "
Output: true
Explanation: s is an empty string "" after removing non-alphanumeric characters.
Since an empty string reads the same forward and backward, it is a palindrome.
 

Constraints:

1 <= s.length <= 2 * 105
s consists only of printable ASCII characters. """

def validPalindrome(s: str) -> bool:
    filtered_string = "".join((ch.lower() for ch in s if ch.isalnum()))
    return filtered_string == filtered_string[::-1]

if __name__ == "__main__":
    test_cases = [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        (" ", True),
        ("No 'x' in Nixon", True),
        ("Was it a car or a cat I saw?", True),
        ("Not a palindrome", False),
    ]

    for s, expected in test_cases:
        result = validPalindrome(s)
        print(f"Input: {s!r} | Expected: {expected} | Result: {result} | Test Passed: {result == expected}")