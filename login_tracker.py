import re
from collections import defaultdict

#pattern to search for username and IP
pattern = re.compile(r'^(\S+)\s+(\d{1,3}(?:\.\d{1,3}){3})')

pairs = [] #list to store username and IP

with open("login_attempts.txt", "r", encoding="utf-8") as file: # encoding="utf-8" search for non-english characters
    for line in file:
        match = pattern.match(line.strip())
        if match:
            username = match.group(1) #captured first group "username"
            ip = match.group(2) #captured second group "IP"
            pairs.append((username, ip)) #add a tuple of (username,ip) in to a pairs list above

# check if the list print properly
# for username,ip in pairs[:200]:
#     print(f"{username}: {ip}")


# count how many times each user tried to login
user_login_count = defaultdict(int)

# track IPs per username
user_ips = defaultdict(set)

#list to store flagged users
red_flag = set()

for username,ip in pairs:
    user_login_count[username] += 1
    user_ips[username].add(ip)

    if user_login_count[username] >= 5 or len(user_ips[username]) > 3:
        red_flag.add(username)

print("Suspicious activity detected:\n")
for username in red_flag:
    print(f"Username: {username}")
    print(f"Total logins: {user_login_count[username]}")
    print(f"IP addresses used: {', '.join(user_ips[username])}")
    print("_" * 50)
