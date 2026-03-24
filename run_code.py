file_name = "logdata.txt" 

user_daily_counts = {}   
hourly_counts = {}       
users_9to5_total = set() 

with open(file_name, "r") as f:
    for line in f:
        parts = line.split()
        if len(parts) >= 5:
            time_val = parts[0]   
            status = parts[2]     
            user = parts[4]       

            if "IN" in status:
                # Task 1: Each User Count
                user_daily_counts[user] = user_daily_counts.get(user, 0) + 1
                
                # Task 2: 9 AM - 5 PM Logic
                hour = int(time_val.split(":")[0])
                if 9 <= hour <= 17:
                    hourly_counts[hour] = hourly_counts.get(hour, 0) + 1
                    users_9to5_total.add(user)

# --- OUTPUT ---
print("\n" + "="*45)
print("TASK 1: EACH USER LOGIN COUNTS")
print("="*45)
for user, count in user_daily_counts.items():
    print(f"User: {user} -> {count} times")

print("\n" + "="*45)
print("TASK 2: HOURLY LOGINS (9 AM - 5 PM)")
print("="*45)
for hour in sorted(hourly_counts.keys()):
    print(f"Hour {hour}:00 -> {hourly_counts[hour]} logins")

print("\n" + "="*45)
print(f"TOTAL UNIQUE USERS (9 AM - 5 PM): {len(users_9to5_total)}")
print("="*45)