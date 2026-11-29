"""
--------------------------------------------------------------------------------
Task: The First Encounter (Asked in: Nintendo)
Platform: DataDriven.io
Difficulty: Easy
Concepts: Dictionaries (Hash Maps), enumerate(), Loops, Conditionals

Business Logic / Problem Statement:
You are given a string s. Return a dict that maps each distinct character in s
to the index where it first appears.

Examples:
- Input: s = "hello" -> Output: {"h": 0, "e": 1, "l": 2, "o": 4}
- Input: s = "abc"   -> Output: {"a": 0, "b": 1, "c": 2}
--------------------------------------------------------------------------------
"""

# Iterating through characters with indices and recording only the first occurrence
def string_to_number_mapping(s: str) -> dict:
  something = {}
  for number, letter in enumerate(s):
    if letter in something:
      continue
    else:
      something[letter] = number

  return something
