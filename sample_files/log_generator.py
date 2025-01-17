import csv
import random

# Ask user for input
num_users = int(input("Enter the number of users: "))
num_apps = int(input("Enter the number of applications: "))
num_rows = int(input("Enter the number of rows: "))
output_file = input("Enter the output file name: ")

# Define constants for the data
users = [f"user{i}" for i in range(1, num_users + 1)]  # List of users
applications = [f"App{i}" for i in range(1, num_apps + 1)]  # List of applications
actions = ["created user", "application accessed", "updated settings", "deleted user", "logged in"]

# Combine users and applications for the target column
possible_targets = users + applications

# Generate random rows
data = []
for _ in range(num_rows):
    source = random.choice(users)
    target = random.choice(possible_targets)
    while target == source:  # Ensure source and target are not the same
        target = random.choice(possible_targets)
    action = random.choice(actions)
    data.append([source, target, action])

# Write to a CSV file
with open(output_file, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["source", "target", "action"])  # Write header
    writer.writerows(data)  # Write data

print(f"CSV file '{output_file}' generated successfully!")