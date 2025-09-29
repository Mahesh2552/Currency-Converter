# Currency Converter (CLI)

Convert amounts between currencies using live rates from ExchangeRate API v6.

## Features
- Fetch latest conversion rates from the API
- Convert from a source currency to one or multiple target currencies
- Nicely formatted console output
- Handles invalid currency codes and network errors

## Requirements
- Python 3.8+
- Dependency: `requests`

Install dependency:
```bash
pip install requests
```

## Run
```bash
python3 currency_converter.py
```

## Usage
You will be prompted to enter:
- Amount (numeric)
- Source currency code (e.g., `USD`, `INR`, `EUR`)
- Comma-separated target currencies (e.g., `INR,EUR,GBP`)

The script converts by normalizing to USD internally and then to each target currency.

## Example Session
```
================================================================================
                               Multi-Currency Converter
================================================================================
Available currencies : USD, EUR, INR, ...
Enter amount: 100
From currency (e.g., USD): USD
Enter target currencies separated by commas (e.g., INR,EUR,GBP): INR,EUR

================================================================================
                             Conversion Results
================================================================================
From       : 100.0 USD
To                      Converted Amount
--------------------------------------------------------------------------------
INR                          8325.00
EUR                             92.15
================================================================================
```

## Notes
- This example uses a hard-coded API key and base URL for demonstration. For production, store API keys securely and respect API limits.

## Project Structure
- `currency_converter.py`: CLI and conversion logic using the API
