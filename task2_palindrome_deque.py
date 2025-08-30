"""
Task 2: Palindrome check using collections.deque.

- Ignores case and whitespace.
- Works for both even and odd length strings.
"""

from collections import deque
from typing import Deque

def is_palindrome(text: str) -> bool:
    """
    Check if the given string is a palindrome using a deque.
    Non-alphanumeric characters are ignored; case-insensitive.
    """
    # Normalize: keep only alphanumeric, lowercased
    filtered = (ch.lower() for ch in text if ch.isalnum())
    d: Deque[str] = deque(filtered)

    # Compare ends until they meet/cross
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True

def main() -> None:
    print("Enter a string to check for palindrome (Ctrl+C to exit):")
    try:
        while True:
            s = input("> ")
            result = is_palindrome(s)
            print("Palindrome! ^^" if result else "Not a palindrome :(")
    except KeyboardInterrupt:
        print("\n[EXIT] Bye!")

if __name__ == "__main__":
    main()