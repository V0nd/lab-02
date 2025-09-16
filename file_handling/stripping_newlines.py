with open('file_handling/sample.txt', 'r') as f:
    for i, line in enumerate(f, start=1):
        print(f"{i}: {line.strip()}")