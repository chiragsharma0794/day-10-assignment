from collections import defaultdict


Q1_ANSWER = """
Q1. Time complexity of dictionary operations

Lookup, insert, and delete in a Python dictionary are average O(1) because dictionaries are implemented using hash tables.

Why average O(1):
A key is hashed to compute an index, so Python can directly reach the expected storage location without scanning all items.

Why worst case O(n):
If many keys produce collisions and land in the same probe sequence, Python may need to inspect many positions.

Hashing for integers:
Integer hashing is straightforward because the hash is closely related to the integer value itself.

Hashing for strings:
String hashing depends on the characters in the string. Python computes a hash value based on the content of the string.

When to choose dict over list:
Use a dictionary when you need fast key based lookup, updates, and membership checks.
Use a list when order matters and you mainly access elements by position.
"""


def group_anagrams(words: list[str]) -> dict[str, list[str]]:
    """Group words by sorted-character anagram signature."""
    groups = defaultdict(list)

    for word in words:
        key = "".join(sorted(word))
        groups[key].append(word)

    return dict(groups)


def char_freq(text: str) -> list[tuple[str, int]]:
    """Return character frequencies sorted in descending order of count."""
    freq = {}

    for char in text:
        freq[char] = freq.get(char, 0) + 1

    sorted_freq = sorted(freq.items(), key=lambda item: item[1], reverse=True)
    return sorted_freq


if __name__ == "__main__":
    print(Q1_ANSWER)
    print("Grouped anagrams:")
    print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    print()
    print("Character frequencies:")
    print(char_freq("mississippi"))