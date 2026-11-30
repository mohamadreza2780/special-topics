
from datetime import datetime
from collections import defaultdict

logins = defaultdict(list)

print("=== Login System ===")
print("Enter 'exit' to finish.\n")

while True:
    username = input("Username: ").strip()

    if username.lower() == "exit":
        break

    if not username:
        print("Username cannot be empty!")
        continue

    time_text = input(
        "Login time (YYYY-MM-DD HH:MM): "
    ).strip()

    try:
        login_time = datetime.strptime(
            time_text, "%Y-%m-%d %H:%M"
        )
    except ValueError:
        print("Invalid date format!")
        continue

    logins[username].append(login_time)
    print("Login recorded successfully.\n")


total_logins = sum(
    len(times) for times in logins.values()
)

unique_users = len(logins)

print("\n========== Login Report ==========")

print("Total login records:", total_logins)
print("Unique users:", unique_users)


print("\nLogin count for each user:")

for username, times in logins.items():
    print(username, ":", len(times))


print("\nUsers who logged in exactly once:")

single_login_users = [
    user for user, times in logins.items()
    if len(times) == 1
]

if single_login_users:
    for user in single_login_users:
        print(user)
else:
    print("No users found.")


print("\nUsers with more than three logins:")

frequent_users = [
    user for user, times in logins.items()
    if len(times) > 3
]

if frequent_users:

    for user in frequent_users:
        print(user)

    print("\nTime differences between consecutive logins:")

    for user in frequent_users:

        sorted_times = sorted(logins[user])

        print("\nUser:", user)

        for i in range(1, len(sorted_times)):

            difference = (
                sorted_times[i] - sorted_times[i - 1]
            )

            print(
                sorted_times[i - 1],
                "to",
                sorted_times[i],
                "Difference:",
                difference
            )

else:
    print("No frequent users found.")


print("\nProgram finished.")
