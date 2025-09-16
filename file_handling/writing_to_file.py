with open('file_handling/sample.txt', 'r') as input_file, open('file_handling/copy.txt', 'w') as output_file:
    for input_line in input_file:
        output_file.write(input_line)