import hashlib
import hmac
import logging
import time
from urllib.parse import urlencode

import requests

class BinanceFuturesTestnetClient:
    BASE_URL = "https://testnet.binancefuture.com"

    def __init__(self, api_key: str, api_secret: str, timeout: int = 15):
        if not api_key or not api_secret:
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET are required.")
        self.api_key = api_key
        self.api_secret = api_secret.encode()
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": api_key})

    def _signed_request(self, method: str, path: str, params: dict):
        payload = dict(params)
        payload["timestamp"] = int(time.time() * 1000)
        payload["recvWindow"] = 5000
        query = urlencode(payload)
        signature = hmac.new(self.api_secret, query.encode(), hashlib.sha256).hexdigest()
        payload["signature"] = signature

        safe_payload = {k: v for k, v in payload.items() if k != "signature"}
        logging.info("API request %s %s params=%s", method, path, safe_payload)

        try:
            response = self.session.request(
                method, self.BASE_URL + path, params=payload, timeout=self.timeout
            )
            try:
                data = response.json()
            except ValueError:
                data = {"raw_response": response.text}

            logging.info("API response status=%s data=%s", response.status_code, data)

            if not response.ok:
                message = data.get("msg", response.text) if isinstance(data, dict) else response.text
                raise RuntimeError(f"Binance API error ({response.status_code}): {message}")
            return data
        except requests.RequestException as exc:
            logging.exception("Network failure")
            raise RuntimeError(f"Network error: {exc}") from exc

    def place_order(self, **params):
        return self._signed_request("POST", "/fapi/v1/order", params)
