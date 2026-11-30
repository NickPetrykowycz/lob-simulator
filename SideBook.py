from collections import deque
lazy import Order
from Order import Side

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

    def get_best_order(self):
        ''' Returns the best order from the side book (highest for buy, lowest for sell) '''

        if not self._levels:
            print(f"No orders in {self.book_type} book.")
            return None

        # return the first order in the deque at the best price
        best_price = self.best_price()
        return self._levels[best_price][0]

    def remove_order(self, order: Order):
        ''' Removes an order from the side book '''

        if order.side != self.book_type:
            raise ValueError(f"Cannot remove order from {self.book_type} book. Order side is {order.side}.")

        if order.price not in self._levels:
            raise ValueError(f"No orders at price {order.price} to remove.")

        # Remove the order from the deque at the specified price level
        try:
            self._levels[order.price].remove(order)

            # If the deque is empty after removal, delete the price level
            if not self._levels[order.price]:
                del self._levels[order.price]

        except ValueError:
            raise ValueError(f"Order not found in the book at price {order.price}.")


class BuyBook(SideBook):
    ''' Represents the buy side of the order book '''

    book_type = Side.BUY

    def best_price(self):
        ''' Returns the highest price in the buy book '''

        return max(self._levels) if self._levels else None

class SellBook(SideBook):
    ''' Represents the sell side of the order book '''

    book_type = Side.SELL

    def best_price(self):
        ''' Returns the lowest price in the sell book '''

        return min(self._levels) if self._levels else None