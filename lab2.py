import re

pattern = r"\d+\.\d+\.\d+\.\d+"
output = []

with open('auth.log', 'r') as f:
    for line in f:
        print(line.strip())
        output.extend(re.findall(pattern, line))

print(output)

unique_ips = set(output)

with open('unique_ips.txt', 'w') as f:
    print("Unique IPs:")
    for ip in unique_ips:
        print(ip)
        f.write(f"{ip}\n")