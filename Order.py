from dataclasses import dataclass

SIDES           = ['buy', 'sell']
ORDER_TYPES     = ['market', 'limit']
TIME_IN_FORCE   = ['day']

@dataclass
class Order():
    ''' Represents a single order in the order book '''

    # Order attributes
    side:           str
    price:          int | None   # in integer ticks (None for market orders) (this is a design choice to avoid floating point issues)
    quantity:       int
    order_type:     str
    time_in_force:  str 
    order_id:       int | None = None  # assigned by the book on acceptance
    
    def __post_init__(self):
        if self.side not in SIDES:
            raise ValueError(f"Invalid side: {self.side}. Must be one of {SIDES}")
        if self.order_type not in ORDER_TYPES:
            raise ValueError(f"Invalid order type: {self.order_type}. Must be one of {ORDER_TYPES}")
        if self.time_in_force not in TIME_IN_FORCE:
            raise ValueError(f"Invalid time in force: {self.time_in_force}. Must be one of {TIME_IN_FORCE}")
        if self.order_type == 'limit' and (not isinstance(self.price, int) or self.price <= 0):
            raise ValueError(f"Limit order needs a positive integer price in ticks. Given: {self.price}")
        if self.order_type == 'market' and self.price is not None:
            raise ValueError(f"Market orders should not have a price. Given: {self.price}")
        if self.quantity <= 0:
            raise ValueError(f"Quantity must be positive. Given: {self.quantity}")