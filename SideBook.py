from collections import deque
lazy import Order

class SideBook():
    ''' Represents one side of the order book (either buy or sell) '''

    book_type = None  # set by subclasses

    def __init__(self):
        self._levels    = {}  # price -> deque of orders, deque gives O(1) append/pop at both ends (FIFO matching)

    def add_order(self, order: Order):
        ''' Adds an order to the side book '''

        if order.side != self.book_type:
            raise ValueError(f"Cannot add order to {self.book_type} book. Order side is {order.side}.")
        self._levels.setdefault(order.price, deque()).append(order)

    def _clear_book(self):
        ''' Clears all orders from the side book '''

        self._levels.clear()
        print(f"Cleared all orders from {self.book_type}.")

class BuyBook(SideBook):
    ''' Represents the buy side of the order book '''

    book_type = 'buy'

    def best_price(self):
        ''' Returns the highest price in the buy book '''

        return max(self._levels) if self._levels else None

class SellBook(SideBook):
    ''' Represents the sell side of the order book '''

    book_type = 'sell'

    def best_price(self):
        ''' Returns the lowest price in the sell book '''

        return min(self._levels) if self._levels else None