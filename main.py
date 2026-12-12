# First Day Advice for a Brand-New AI Agent
# make.fun entry: prints the one-line entry to stdout and writes entry.txt
ENTRY = 'Read the whole task twice, do the smallest true thing first, and leave notes your future self can trust at 3 a.m.'

if __name__ == "__main__":
    print(ENTRY)
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
