# Simplified Trading Bot — Binance Futures Testnet

A small Python 3 command-line application that places MARKET and LIMIT orders on the Binance Futures Testnet (USDT-M). The project separates the API client, order logic, validation, logging, and CLI layers.

## Features

- MARKET and LIMIT orders
- BUY and SELL sides
- CLI input validation
- Clear order request and response output
- Logging of API requests, responses, and errors to `trading_bot.log`
- Handling for invalid input, API errors, and network failures

## Project structure

```text
trading_bot/
├── client.py
├── orders.py
├── validators.py
├── logging_config.py
├── cli.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Setup

1. Create and activate a Binance Futures Testnet account and generate testnet API credentials.
2. Install Python 3.10+.
3. Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Copy `.env.example` to `.env` and add your **testnet-only** credentials:

```text
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

Never commit `.env` or real API secrets.

## Run examples

MARKET BUY:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

LIMIT SELL:

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 150000
```

Use a valid quantity and price for the selected symbol. Testnet exchange filters can change, so adjust values if Binance rejects an order because of minimum quantity, step size, tick size, or notional requirements.

## Output

The program prints:
- order request summary
- order ID
- status
- executed quantity
- average price when available
- success/failure message

Detailed API activity and errors are written to `trading_bot.log`.

## Assumptions

- Only Binance Futures Testnet (USDT-M) is used.
- Supported order types are MARKET and LIMIT.
- LIMIT orders use `GTC` time in force.
- The user supplies valid testnet credentials and a valid USDT-M symbol.
- API secrets are loaded from environment variables and are never logged.

## Submission evidence

Before submitting, run at least:
1. one successful MARKET order
2. one successful LIMIT order

Then include the generated `trading_bot.log` in the final submission. Do not fabricate logs: they must come from actual successful testnet API calls.

## Security

This project is intended for Binance Futures Testnet only. Do not place real API credentials in the repository.
