from functools import cache

@cache
def findmax(s, ndigits):
    if len(s) == ndigits:
        return int(s)
    elif ndigits == 1:
        return int(max(s)) # this works since '9' > '1'
    else:
        return max(
            int(s[0] + str(findmax(s[1:], ndigits - 1))),
            findmax(s[1:], ndigits))


with open('input03.txt') as fp:
    xs = [line.strip() for line in fp]

print(sum(findmax(x,  2) for x in xs))
print(sum(findmax(x, 12) for x in xs))

# faster (?) way: preprocess each line - for each index in the line,
# find the index of the next digit that is larger. e.g.
# index      0 1 2 3 4 5 6 7 8 9 A B C D E
# line      '2 3 4 2 3 4 2 3 4 2 3 4 2 7 8'
# processed  1 2 D 4 5 D 7 8 D 9 A D D E F
# Then, for each digit, determine the window from which the next digit
# could come; check the processed index; and if that processed index is
# too large, include the current digit in the final result.
# e.g.
# At index 0, '2', the allowable range for the next digit's index is 0-3
# (since if index 3 was chosen, all remaining digits would have to be
# included to make a 12-digit number.)
# the processed value, 1, is within this range; so exclude the current '2'.
# At index 1, '3', the allowable range is 1-3. The processed value is 2,
# so exclude the current '3'.
# At index 2, '4', the allowable range is 2-3. The processed value is D,
# which is outside the range, so INCLUDE the current '4'.
# At index 3, '2', the allowable range is 3-4. (We require 1 less digit,
# so the upper bound has increased.) processed value is 4. Ignore this '2'.
# At index 4, '3', the allowable has been reduced to a single value,
# so we must choose this and all remaining digits.
