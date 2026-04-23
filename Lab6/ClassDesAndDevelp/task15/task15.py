nums = list(map(int, input().split()))
cmds = {"make_negative": lambda x: -abs(x) if x > 0 else x,
        "square": lambda x: x**2,
        "strange_command": lambda x: x+1 if x % 5 == 0 else x}
while True:
    try:
        c = input()
        nums = [cmds[c](x) for x in nums]
        print(*nums)
    except EOFError: break