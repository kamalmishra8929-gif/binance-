import argparse
import json
import sys

from bot.logging_config import setup_logger
from bot.orders import OrderService

logger = setup_logger(__name__)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL", "buy", "sell"], help="BUY or SELL")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT", "market", "limit"], help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity, e.g. 0.001")
    parser.add_argument("--price", help="Required for LIMIT orders, e.g. 65000")
    return parser


def print_summary(args, response: dict):
    print("\n===== ORDER REQUEST SUMMARY =====")
    print(f"Symbol     : {args.symbol.upper()}")
    print(f"Side       : {args.side.upper()}")
    print(f"Order Type : {args.type.upper()}")
    print(f"Quantity   : {args.quantity}")
    if args.price:
        print(f"Price      : {args.price}")

    print("\n===== ORDER RESPONSE DETAILS =====")
    print(f"Order ID    : {response.get('orderId')}")
    print(f"Status      : {response.get('status')}")
    print(f"Executed Qty: {response.get('executedQty')}")
    print(f"Avg Price   : {response.get('avgPrice')}")
    print("\nFull Response:")
    print(json.dumps(response, indent=2))
    print("\nSUCCESS: Order request completed.")


def main():
    parser = build_parser()
    args = parser.parse_args()

    try:
        service = OrderService()
        response = service.create_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
        )
        print_summary(args, response)
    except Exception as exc:
        logger.exception("Order failed")
        print(f"\nFAILED: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
