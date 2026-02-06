import os
from binance.client import Client

class BinanceClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        # No timeout argument here — keeps compatibility with your installed python-binance version
        self.client = Client(api_key, api_secret, testnet=True)

    def get_account(self):
        return self.client.get_account()

    def get_open_orders(self, symbol=None):
        return self.client.get_open_orders(symbol=symbol)

    def place_order(self, symbol, side, order_type, quantity, price=None):
        if order_type.upper() == "LIMIT":
            return self.client.create_order(
                symbol=symbol,
                side=side,
                type=order_type.upper(),
                timeInForce="GTC",
                quantity=quantity,
                price=str(price)
            )
        else:
            return self.client.create_order(
                symbol=symbol,
                side=side,
                type=order_type.upper(),
                quantity=quantity
            )

    def cancel_order(self, symbol, order_id):
        return self.client.cancel_order(symbol=symbol, orderId=order_id)
