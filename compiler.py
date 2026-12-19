def run_brainfuck(code, input_str=""):
    tape = [0] * 30000
    dp = 0
    ip = 0
    output = []
    input_data = [ord(c) for c in input_str]
    input_ptr = 0
    
    loop_map = {}
    stack = []
    for i, char in enumerate(code):
        if char == '[':
            stack.append(i)
        elif char == ']':
            start = stack.pop()
            loop_map[start] = i
            loop_map[i] = start

    steps = 0
    max_steps = 10000000 

    while ip < len(code) and steps < max_steps:
        cmd = code[ip]
        if cmd == '>': dp += 1
        elif cmd == '<': dp -= 1
        elif cmd == '+': tape[dp] = (tape[dp] + 1) % 256
        elif cmd == '-': tape[dp] = (tape[dp] - 1) % 256
        elif cmd == '.': output.append(chr(tape[dp]))
        elif cmd == ',':
            if input_ptr < len(input_data):
                tape[dp] = input_data[input_ptr]
                input_ptr += 1
            else:
                tape[dp] = 0
        elif cmd == '[':
            if tape[dp] == 0: ip = loop_map[ip]
        elif cmd == ']':
            if tape[dp] != 0: ip = loop_map[ip]
        ip += 1
        steps += 1
    return "".join(output)

# print(run_brainfuck("++++++++[>++++++++<-]>+."))
