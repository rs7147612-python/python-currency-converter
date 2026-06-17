# Currency Converter in Python
# Features:
# - Convert Between Currencies
# - Real-Time Exchange Rates
# Skills Used:
# - API Integration
# - JSON Parsing

import requests

API_KEY = "YOUR_API_KEY"

def convert_currency(from_currency, to_currency, amount):
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{from_currency}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        if to_currency in data["conversion_rates"]:
            rate = data["conversion_rates"][to_currency]
            converted_amount = amount * rate

            print("\n===== Currency Conversion =====")
            print(f"💰 {amount} {from_currency} = {converted_amount:.2f} {to_currency}")
            print(f"📈 Exchange Rate: 1 {from_currency} = {rate} {to_currency}")

        else:
            print("❌ Invalid target currency code!")

    else:
        print("❌ Failed to fetch exchange rates!")


# Main Program
print("===== Currency Converter =====")

from_currency = input("Enter source currency (e.g., USD): ").upper()
to_currency = input("Enter target currency (e.g., INR): ").upper()
amount = float(input("Enter amount: "))

convert_currency(from_currency, to_currency, amount)
