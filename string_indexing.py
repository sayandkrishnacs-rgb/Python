
"""
Demonstrations of Python string indexing and slicing.

Examples shown:
- positive indexing (index from 0)
- negative indexing (index from -1)
- slicing with start:stop
- open-ended slices (:stop, start:)
- slicing with step (start:stop:step)
- reversing a string with slice [::-1]

Run this file to see outputs.
"""

s = "Hello, World!"

# positive indexing: first character (index 0)
print("s:", s)
print("s[0]:", s[0])  # 'H'

# positive indexing: index 7
print("s[7]:", s[7])  # 'o'

# negative indexing: last character is index -1
print("s[-1]:", s[-1])  # '!'
print("s[-2]:", s[-2])  # 'd'

# slicing start:stop (stop is exclusive)
print("s[0:5]:", s[0:5])  # 'Hello' (characters 0..4)
print("s[7:12]:", s[7:12])  # 'World' (7..11)

# open-ended slices
print("s[:5]:", s[:5])   # from start to index 4
print("s[7:]:", s[7:])   # from index 7 to end

# slicing with step
print("s[0:12:2]:", s[0:12:2])  # every 2nd char from 0 to 11

# negative step (reverse)
print("s[::-1]:", s[::-1])  # reversed string

# single-character access vs slicing one character
print("s[1]:", s[1], type(s[1]))      # str of length 1
print("s[1:2]:", s[1:2], type(s[1:2]))  # also str of length 1

# out-of-range indexes raise IndexError for single index access
try:
	print(s[100])
except Exception as e:
	print("s[100] ->", type(e).__name__)

# out-of-range slicing does NOT raise, returns shorter string
print("s[0:100]:", s[0:100])

# strings are immutable: assignment to an index fails
try:
	s[0] = 'h'
except Exception as e:
	print("s[0] = 'h' ->", type(e).__name__)
