# This one was pretty alright, though I'm still not sure why it doesn't work when I use a dict for the memory instead of a list. Only noticed I could use a list when I saw the cells ranging from 0-5 and suddenly worked.

def run_instructions(line: str):
    matching = {}
    st = []
    for i, char in enumerate(line):
        if char == "[":
            st.append(i)
        if char == "]":
            j = st.pop()
            matching[i] = j
            matching[j] = i

    mem = [0 for _ in range(6)]
    prev_l_bracket, prev_state = -1, mem.copy()
    i, cell = 0, 0
    while i < len(line):
        char = line[i]

        match char:
            case "+":
                mem[cell] += 1
            case "-":
                mem[cell] -= 1
            case "<":
                cell -= 1
            case ">":
                cell += 1
            case "[":
                if prev_l_bracket == i:
                    diff = {}
                    for j, v in enumerate(prev_state):
                        diff[j] = v - mem[j]

                    times = int(mem[cell] / diff[cell])
                    for k, v in diff.items():
                        mem[k] -= v * times
                else:
                    prev_l_bracket = i
                    prev_state = mem.copy()

                if mem[cell] == 0:
                    i = matching[i]
            case "]":
                i = matching[i] - 1
            case ".":
                print(f"Value of cell #{cell}: {mem[cell]}")

        i += 1