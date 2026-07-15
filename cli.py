import argparse
import os
import sys

from dotenv import load_dotenv

from client import BinanceFuturesTestnetClient
from logging_config import setup_logging
from orders import place_order
from validators import (
    positive_number,
    validate_order_type,
    validate_side,
    validate_symbol,
)

def build_parser():
    parser = argparse.ArgumentParser(
        description="Place MARKET or LIMIT orders on Binance Futures Testnet (USDT-M)."
    )
    parser.add_argument("--symbol", required=True, help="Example: BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", dest="order_type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", help="Required for LIMIT orders")
    return parser

def main():
    load_dotenv()
    setup_logging()
    args = build_parser().parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = positive_number(args.quantity, "Quantity")

        price = None
        if order_type == "LIMIT":
            if args.price is None:
                raise ValueError("--price is required for LIMIT orders.")
            price = positive_number(args.price, "Price")
        elif args.price is not None:
            print("Note: --price is ignored for MARKET orders.")

        print("\nOrder request summary")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        if price:
            print(f"Price: {price}")

        client = BinanceFuturesTestnetClient(
            os.getenv("BINANCE_API_KEY", ""),
            os.getenv("BINANCE_API_SECRET", ""),
        )
        result = place_order(client, symbol, side, order_type, quantity, price)

        print("\nOrder response details")
        print(f"Order ID: {result.get('orderId', 'N/A')}")
        print(f"Status: {result.get('status', 'N/A')}")
        print(f"Executed quantity: {result.get('executedQty', 'N/A')}")
        print(f"Average price: {result.get('avgPrice', 'N/A')}")
        print("SUCCESS: Order submitted to Binance Futures Testnet.")
    except (ValueError, RuntimeError) as exc:
        print(f"FAILURE: {exc}")
        sys.exit(1)
    except Exception as exc:
        print(f"FAILURE: Unexpected error: {exc}")
        sys.exit(1)

if __name__ == "__main__":
    main()
