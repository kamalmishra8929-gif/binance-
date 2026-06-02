# Binance Futures Testnet Trading Bot

A small Python CLI application that places **MARKET** and **LIMIT** orders on **Binance USD-M Futures Testnet**.

## Features

- Places BUY/SELL MARKET orders
- Places BUY/SELL LIMIT orders
- CLI input validation
- Clean separate client, order service, validators, and logging
- Logs API requests/responses/errors to `logs/trading_bot.log`

## Project Structure

text
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py              # Binance REST API wrapper
│   ├── orders.py              # Order placement logic
│   ├── validators.py          # Input validation
│   └── logging_config.py      # Logging setup
├── cli.py                     # CLI entry point
├── requirements.txt
├── .env.example
└── README.md


## Setup Steps

### 1. Create and activate virtual environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add API credentials

Create a `.env` file by copying `.env.example`:

```bash
cp .env.example .env
```

On Windows, you can manually create `.env` and paste:

```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_secret_key_here
BINANCE_BASE_URL=https://testnet.binancefuture.com
```

Use only Binance Futures Testnet credentials. Do not use real trading keys.

## How to Run

### MARKET BUY example

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```


### MARKET SELL example

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

### LIMIT BUY example

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

### LIMIT SELL example

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 90000
```

## Output

The CLI prints:

- order request summary
- order response details
- orderId
- status
- executedQty
- avgPrice, if available
- success/failure message

## Logs

Logs are stored in:

```text
logs/trading_bot.log
```

Submit logs for at least:

- one MARKET order
- one LIMIT order

## Assumptions

- This project is for Binance USD-M Futures Testnet only.
- Base URL used: `https://testnet.binancefuture.com`
- The user already has valid Futures Testnet API credentials.
- Quantity and price must match Binance symbol rules. If not, Binance will return an API error.
