from dataclasses import dataclass

@dataclass (frozen=True)
class Trade:
    ''' Represents a single trade in the order book '''

    # Trade attributes
    price:          int     # in integer ticks (matching price on Order class)
    quantity:       int
    buy_order_id:   int
    sell_order_id:  int
    aggressor_side: str     # 'buy' or 'sell', indicates which side initiated the trade