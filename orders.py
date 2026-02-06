def format_order_response(response):
    return {
        "orderId": response.get("orderId"),
        "status": response.get("status"),
        "symbol": response.get("symbol"),
        "side": response.get("side"),
        "type": response.get("type"),
        "price": response.get("price"),
        "origQty": response.get("origQty"),
        "executedQty": response.get("executedQty")
    }
