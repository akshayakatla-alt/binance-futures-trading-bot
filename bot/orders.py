from bot.logging_config import logger

class OrderManager:

    def __init__(self, client):
        self.client = client

    def place_market_order(
        self,
        symbol,
        side,
        quantity
    ):

        response = self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(
            f"Market Order Response: {response}"
        )

        return response

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):

        response = self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logger.info(
            f"Limit Order Response: {response}"
        )

        return response