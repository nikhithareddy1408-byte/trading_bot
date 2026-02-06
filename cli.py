import typer
import logging
from client import BinanceClient

# Configure logging
logging.basicConfig(
    filename="trading.log",   # log file will be created in your project folder
    level=logging.INFO,       # INFO level means normal actions are logged
    format="%(asctime)s - %(levelname)s - %(message)s"
)

app = typer.Typer()

@app.command()
def place(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """Place a new order"""
    try:
        client = BinanceClient()
        response = client.place_order(symbol, side, order_type, quantity, price)
        typer.echo(response)
        logging.info(f"Placed {side} {order_type} order: {quantity} {symbol} at {price if price else 'MARKET'} | Response: {response}")
    except Exception as e:
        typer.echo(f"Error: {e}")
        logging.error(f"Failed to place order: {e}")

@app.command()
def balance():
    """Check account balances"""
    try:
        client = BinanceClient()
        account = client.get_account()
        balances = account['balances']
        important_assets = ["BTC", "USDT", "BNB", "ETH", "USD"]

        typer.echo("Your key balances:")
        for asset in balances:
            free = float(asset['free'])
            locked = float(asset['locked'])
            if (free > 0 or locked > 0) and asset['asset'] in important_assets:
                typer.echo(f"{asset['asset']}: Free={free} Locked={locked}")
        logging.info("Checked balances successfully")
    except Exception as e:
        typer.echo(f"Error: {e}")
        logging.error(f"Failed to check balances: {e}")

@app.command()
def orders(symbol: str = "BTCUSDT"):
    """View open orders for a symbol"""
    try:
        client = BinanceClient()
        open_orders = client.get_open_orders(symbol=symbol)
        if not open_orders:
            typer.echo("No open orders.")
            logging.info(f"No open orders for {symbol}")
        else:
            typer.echo(f"{'OrderId':<10} {'Symbol':<10} {'Side':<6} {'Price':<12} {'Qty':<10} {'Status':<10}")
            for order in open_orders:
                typer.echo(f"{order['orderId']:<10} {order['symbol']:<10} {order['side']:<6} {order['price']:<12} {order['origQty']:<10} {order['status']:<10}")
            logging.info(f"Viewed open orders for {symbol}: {open_orders}")
    except Exception as e:
        typer.echo(f"Error: {e}")
        logging.error(f"Failed to view orders: {e}")

@app.command()
def cancel(symbol: str, order_id: int):
    """Cancel an open order by ID"""
    try:
        client = BinanceClient()
        response = client.cancel_order(symbol, order_id)
        typer.echo(f"Cancelled order {order_id} for {symbol}: {response}")
        logging.info(f"Cancelled order {order_id} for {symbol} | Response: {response}")
    except Exception as e:
        typer.echo(f"Error: {e}")
        logging.error(f"Failed to cancel order {order_id} for {symbol}: {e}")

if __name__ == "__main__":
    app()
