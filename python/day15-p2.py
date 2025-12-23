import re

def decode_const(m):
    a = len(m.group(1))
    if m.group(2):
        a *= len(m.group(3))
    return a

def decode_base(m):
    return len(m.group(1))

s='++++++++++++>+<[->[->++<]>[-<+>]<<]>.>++++[->+++++<]>>+<[->[->+++<]>[-<+>]<<]>[-<<+>>]<<<[->[->+>+<<]>[-<+>]<<]>>>.'
s = input("Input program: ") or s

exponent_pattern = re.compile(r'\+<\[->\[->(\+*)<\]>\[-<\+>\]<<]>')
const_pattern = re.compile(r'(\++)(\[->(\++)<\])?>')

first_power_m = const_pattern.search(s)
upto = first_power_m.span()[1]
first_base_m = exponent_pattern.search(s, upto)
upto = first_base_m.span()[1]

print(part_1 :=
      (decode_base(first_base_m) ** decode_const(first_power_m)))

second_power_m = const_pattern.search(s, upto)
upto = second_power_m.span()[1]
second_base_m = exponent_pattern.search(s, upto)

print(part_2 :=
      (part_1 * (decode_base(second_base_m) ** decode_const(second_power_m))))
