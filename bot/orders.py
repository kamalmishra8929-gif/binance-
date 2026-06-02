from .client import BinanceFuturesClient
from .logging_config import setup_logger
from .validators import validate_order_inputs

logger = setup_logger(__name__)


class OrderService:
    def __init__(self, client: BinanceFuturesClient | None = None):
        self.client = client or BinanceFuturesClient()

    def create_order(self, symbol: str, side: str, order_type: str, quantity: str, price: str | None = None) -> dict:
        symbol, side, order_type, quantity, price = validate_order_inputs(
            symbol, side, order_type, quantity, price
        )

        logger.info(
            "Validated order: symbol=%s side=%s type=%s quantity=%s price=%s",
            symbol, side, order_type, quantity, price
        )

        return self.client.place_order(symbol, side, order_type, quantity, price)
