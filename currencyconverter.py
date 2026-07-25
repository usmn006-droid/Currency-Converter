import requests
from_currency = input("From Currency: ").upper()
to_currency = input("To Currency: ").upper()
amount = float(input("Amount: "))
url = f"https://open.er-api.com/v6/latest/{from_currency}"
response = requests.get(url)
data = response.json()
rates = data["rates"][to_currency]
converted_amount = amount * rates
print(f"\n======Currency Converter=======")
print(f"{amount} {from_currency} = {converted_amount:.2f} {to_currency}")