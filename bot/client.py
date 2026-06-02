import hashlib
import hmac
import os
import time
from urllib.parse import urlencode

import requests
from dotenv import load_dotenv

from .logging_config import setup_logger

load_dotenv()
logger = setup_logger(__name__)


class BinanceFuturesClient:
    """Small REST client for Binance USD-M Futures Testnet."""

    def __init__(self, api_key: str | None = None, api_secret: str | None = None, base_url: str | None = None):
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")
        self.base_url = (base_url or os.getenv("BINANCE_BASE_URL") or "https://testnet.binancefuture.com").rstrip("/")

        if not self.api_key or not self.api_secret:
            raise ValueError("Missing API credentials. Set BINANCE_API_KEY and BINANCE_API_SECRET in .env")

        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})

    def _sign(self, params: dict) -> dict:
        query_string = urlencode(params, doseq=True)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        params["signature"] = signature
        return params

    def _request(self, method: str, path: str, params: dict | None = None, signed: bool = False) -> dict:
        params = params or {}
        if signed:
            params["timestamp"] = int(time.time() * 1000)
            params["recvWindow"] = 5000
            params = self._sign(params)

        url = f"{self.base_url}{path}"
        safe_params = {k: v for k, v in params.items() if k not in {"signature"}}
        logger.info("API request: %s %s params=%s", method, path, safe_params)

        try:
            response = self.session.request(method=method, url=url, params=params, timeout=15)
            response.raise_for_status()
            data = response.json()
            logger.info("API success: %s %s response=%s", method, path, data)
            return data
        except requests.exceptions.HTTPError as exc:
            try:
                error_data = response.json()
            except Exception:
                error_data = response.text
            logger.error("API HTTP error: %s", error_data)
            raise RuntimeError(f"Binance API error: {error_data}") from exc
        except requests.exceptions.RequestException as exc:
            logger.error("Network error: %s", exc)
            raise RuntimeError(f"Network error: {exc}") from exc

    def place_order(self, symbol: str, side: str, order_type: str, quantity: str, price: str | None = None) -> dict:
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params.update({
                "timeInForce": "GTC",
                "price": price,
            })

        return self._request("POST", "/fapi/v1/order", params=params, signed=True)
