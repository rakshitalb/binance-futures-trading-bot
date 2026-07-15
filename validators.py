from decimal import Decimal, InvalidOperation

def validate_symbol(symbol: str) -> str:
    symbol = symbol.strip().upper()
    if not symbol or not symbol.endswith("USDT") or not symbol.isalnum():
        raise ValueError("Symbol must be a valid USDT-M symbol, e.g. BTCUSDT.")
    return symbol

def validate_side(side: str) -> str:
    side = side.upper()
    if side not in {"BUY", "SELL"}:
        raise ValueError("Side must be BUY or SELL.")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper()
    if order_type not in {"MARKET", "LIMIT"}:
        raise ValueError("Order type must be MARKET or LIMIT.")
    return order_type

def positive_number(value: str, name: str) -> str:
    try:
        number = Decimal(value)
    except InvalidOperation:
        raise ValueError(f"{name} must be a number.")
    if number <= 0:
        raise ValueError(f"{name} must be greater than zero.")
    return format(number, "f")
