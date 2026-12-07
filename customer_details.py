import requests


customer_id = input("Enter Customer ID: ")

url = f"https://dummyjson.com/users/{customer_id}"

response = requests.get(url,verify=False)

if response.status_code == 200:
   customer = response.json()
   print("\n--- Customer Information ---")
   print("Customer Name:", customer["firstName"], customer["lastName"])
   print("Email:", customer["email"])
   print("Phone:", customer["phone"])
   print("Address:", customer["address"]["city"])

else:
   print("Customer not found!")