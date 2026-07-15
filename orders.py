import logging

def place_order(client, symbol, side, order_type, quantity, price=None):
    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }
    if order_type == "LIMIT":
        params.update({"price": price, "timeInForce": "GTC"})

    logging.info("Order request summary: %s", params)
    return client.place_order(**params)
