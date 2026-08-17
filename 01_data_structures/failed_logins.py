# List of IP addresses that failed to log in
failed_attempts = ["192.168.1.1", "10.0.0.5", "192.168.1.1", "192.168.1.1", "172.16.0.2", "192.168.1.1"]

# Empty dictionary to store total counts for each IP
failed_counts = {}

# Step 1: Count how many times each IP appears
for attempt in failed_attempts:
    if attempt in failed_counts:
        failed_counts[attempt] += 1  # Add 1 if we already saw this IP
    else:
        failed_counts[attempt] = 1   # Set count to 1 if it's the first time

# Step 2: Check which IPs passed the danger limit
for ip, count in failed_counts.items():
    if count > 3:
        print(f'dangerous ip : {ip} , (failed attempts : {count})')
    else:
        print(f'safe ip : {ip} (failed attempts: {count})')