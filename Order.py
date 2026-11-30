from dataclasses import dataclass
from enum import Enum

class Side(Enum):
    BUY  = 'buy'
    SELL = 'sell'

class OrderType(Enum):
    MARKET = 'market'
    LIMIT  = 'limit'

class TimeInForce(Enum):
    DAY = 'day'

@dataclass
class Order():
    ''' Represents a single order in the order book '''

    # Order attributes
    side:           Side
    price:          int | None   # in integer ticks (None for market orders) (this is a design choice to avoid floating point issues)
    quantity:       int
    order_type:     OrderType
    time_in_force:  TimeInForce
    order_id:       int | None = None  # assigned by the book on acceptance
    
    def __post_init__(self):
        if self.side not in Side:
            raise ValueError(f"Invalid side: {self.side}. Must be one of {list(Side)}")
        if self.order_type not in OrderType:
            raise ValueError(f"Invalid order type: {self.order_type}. Must be one of {list(OrderType)}")
        if self.time_in_force not in TimeInForce:
            raise ValueError(f"Invalid time in force: {self.time_in_force}. Must be one of {list(TimeInForce)}")
        if self.order_type == OrderType.LIMIT and (not isinstance(self.price, int) or self.price <= 0):
            raise ValueError(f"Limit order needs a positive integer price in ticks. Given: {self.price}")
        if self.order_type == OrderType.MARKET and self.price is not None:
            raise ValueError(f"Market orders should not have a price. Given: {self.price}")
        if self.quantity <= 0:
            raise ValueError(f"Quantity must be positive. Given: {self.quantity}")