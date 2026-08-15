from abc import ABC
from datetime import datetime
from typing import Any, List

from app.models.marketplace import Marketplace


class PriceMonitoring(ABC):
    # TODO: add interface to db
    def __init__(self, db: Any):
        pass

    def monitor(self, products: List[str], marketplaces: List[Marketplace]):
        pass

    # TODO: add interface to return
    def history(self, productid: str, start: datetime = None, end: datetime = None) -> List[Any]:
        pass

    def remove(self, productid: str):
        pass
