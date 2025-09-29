import requests

# -------------------------------------------------------
# Function to convert currencies using Exchange Rate API
# created API key from https://app.exchangerate-api.com/
# -------------------------------------------------------

def currency_converter():
    """
    Fetch latest currency rates from ExchangeRate API v6 and allow user to:
    - Convert an amount from a source currency to one or multiple target currencies
    - Display results in a structured format
    """
    url = "https://v6.exchangerate-api.com/v6/d19b8397b5788fec8aa67786/latest/USD"

    try:
        # Fetch data from API
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        # Check if API request was successful
        if data.get("result") != "success":
            print("Failed to fetch currency data.")
            return

        rates = data["conversion_rates"]

        # Display welcome message and some available currencies
        print("\n" + "="*80)
        print(f"{'Multi-Currency Converter':^80}")
        print("="*80)
        print("Available currencies :", ", ".join(list(rates.keys())[:]), "...\n") 

        # Get user input
        amount = float(input("Enter amount: "))
        from_currency = input("From currency (e.g., USD): ").upper()

        if from_currency not in rates:
            print("Invalid currency entered.")
            return

        # Convert to USD first
        usd_amount = amount / rates[from_currency]

        # Get target currencies
        to_currencies = input("Enter target currencies separated by commas (e.g., INR,EUR,GBP): ").upper().split(",")

        # Display results in structured format
        print("\n" + "="*80)
        print(f"{'Conversion Results':^80}")
        print("="*80)
        print(f"{'From':<10}: {amount} {from_currency}")
        print(f"{'To':<10} {'Converted Amount':>20}")
        print("-"*80)

        for to_currency in to_currencies:
            to_currency = to_currency.strip()
            if to_currency in rates:
                converted = usd_amount * rates[to_currency]
                print(f"{to_currency:<10} {converted:>20.2f}")
            else:
                print(f"{to_currency:<10} {'Invalid currency':>20}")

        print("="*80)

    except requests.exceptions.RequestException as e:
        print(f"Error fetching rates: {e}")
    except ValueError:
        print("Invalid input. Please enter numbers only.")


# Main function
def main():
    """
    Entry point to run the currency converter.
    """
    currency_converter()


# Starter program
if __name__ == "__main__":
    main()
