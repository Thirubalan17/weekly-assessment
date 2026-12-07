import csv
import json
import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()
api_key = os.getenv("API_KEY")

## Reading from employees.csv and writing employees.json & high_earners.csv
employees = []
high_earners = []

with open("../data/employees.csv", mode="r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames or []

    for row in reader:
        employees.append(row)
        if float(row["salary"]) > 50000:
            high_earners.append(row)

with open("../data/employees.json", mode="w", encoding="utf-8") as f:
    json.dump(employees, f, indent=4)

with open("../data/high_earners.csv", mode="w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(high_earners)

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")

## Fetch users from API and parse nested fields
base_url = "https://jsonplaceholder.typicode.com"

try:
    response = requests.get(f"{base_url}/users", timeout=5)
    response.raise_for_status()
    users = response.json()

    ## Print id, name, and email of the first 3 users
    for user in users[:3]:
        print(f"{user.get('id')} - {user.get('name')} - {user.get('email')}")

    ##Safely parse nested fields (city and company name) using .get()
    parsed_users = []
    for user in users:
        parsed_users.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name"),
        })

    ## Save parsed result to users.json
    with open("../data/users.json", mode="w", encoding="utf-8") as f:
        json.dump(parsed_users, f, indent=4)

    ## Handle 404 on /users/9999
    not_found_res = requests.get(f"{base_url}/users/9999", timeout=5)
    if not_found_res.status_code == 404:
        print("/users/9999 -> 404 Not found")

except requests.exceptions.Timeout:
    print("Request timed out.")
except requests.exceptions.ConnectionError:
    print("Connection error occurred.")
except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")
