import os
import click
from dotenv import load_dotenv

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import (
    validate_side,
    validate_order_type
)

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")


@click.command()
@click.option("--symbol", required=True, help="Trading pair e.g. BTCUSDT")
@click.option("--side", required=True, help="BUY or SELL")
@click.option("--order_type", required=True, help="MARKET or LIMIT")
@click.option("--quantity", required=True, type=float)
@click.option("--price", required=False, type=float)

def main(symbol, side, order_type, quantity, price):

    try:

        validate_side(side)
        validate_order_type(order_type)

        client = BinanceClient(
            API_KEY,
            API_SECRET
        ).get_client()

        order_manager = OrderManager(client)

        print("\n===== ORDER SUMMARY =====")
        print(f"Symbol     : {symbol}")
        print(f"Side       : {side}")
        print(f"Order Type : {order_type}")
        print(f"Quantity   : {quantity}")

        if order_type == "MARKET":

            response = order_manager.place_market_order(
                symbol,
                side,
                quantity
            )

        else:

            if price is None:
                raise ValueError(
                    "Price is required for LIMIT orders"
                )

            response = order_manager.place_limit_order(
                symbol,
                side,
                quantity,
                price
            )

        print("\n===== SUCCESS =====")
        print("Order ID :", response.get("orderId"))
        print("Status   :", response.get("status"))
        print("Executed :", response.get("executedQty"))

    except Exception as e:

        print("\n===== FAILED =====")
        print(str(e))


if __name__ == "__main__":
    main()