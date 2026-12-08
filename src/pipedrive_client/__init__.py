from .deal.schemas import Deal, NewDeal, NewDiscount, UpdateDeal, UpdateDiscount
from .rest_api import PipedriveClient

__all__ = [
    "Deal",
    "NewDeal",
    "NewDiscount",
    "PipedriveClient",
    "UpdateDeal",
    "UpdateDiscount"
]