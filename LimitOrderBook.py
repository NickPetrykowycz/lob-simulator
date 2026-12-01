# This is a Limit Order Book implementation for a trading system. It manages buy and sell orders, matching them based on price and time priority.
# This is a learning implementation and is definitely not production ready. It is meant for educational purposes only.

from enum import Enum
from itertools import count

from PriceTimeMatcher import PriceTimeMatcher
from SideBook import BuyBook, SellBook
lazy from Order import Order, OrderType, Side, TimeInForce

class BookState(Enum):
    AUCTION = 'auction' # accepts orders, no matching until the uncross
    OPEN    = 'open'    # continuous trading
    CLOSED  = 'closed' 

class LimitOrderBook():
    ''' Represents the entire limit order book, containing both buy and sell sides '''

    def __init__(self, name: str, tick_size: float = 0.01):
        self.name       = name
        self.tick_size  = tick_size
        self.state      = BookState.CLOSED
        self.buy_book   = BuyBook()
        self.sell_book  = SellBook()
        self._order_ids = count(1)              # simple counter for generating unique order IDs (can probs be updated later to hash)
        self.matcher    = PriceTimeMatcher(buy_book = self.buy_book, sell_book = self.sell_book)      

        if self.name == "":
            raise ValueError("Order book name cannot be empty.")

    def to_ticks(self, price: float) -> int:
        ''' Converts a price to integer ticks, e.g. 100.30 -> 10030 with a 0.01 tick '''

        return round(price / self.tick_size)

    def open(self):
        ''' Opens the order book for trading '''
        
        if self.state == BookState.OPEN:
            print(f"Order book {self.name} is already open.")
            return

        # call_auction()  # Placeholder
        
        self.state = BookState.OPEN
        print(f"Order book {self.name} is now open for trading.")


    def close(self):
        ''' Closes the order book for trading '''
        
        if self.state == BookState.CLOSED:
            print(f"Order book {self.name} is already closed.")
            return

        self.state = BookState.CLOSED
        print(f"Order book {self.name} is now closed for trading.")

    def call_auction(self):
        ''' Placeholder for call auction logic '''

        print(f"Call auction for order book {self.name} is not implemented yet.")

    def add_order(self, order: Order):
        ''' Adds an order to the appropriate side of the book '''

        if not isinstance(order, Order):
            raise TypeError("Order must be an instance of the Order class.")
        
        if self.state == BookState.CLOSED:
            print(f"Cannot add order. Order book {self.name} is Closed.")
            return

        if order.order_type == OrderType.MARKET:
            raise NotImplementedError("Market orders need matching, which isn't built yet.")

        if order.order_id is not None:
            raise ValueError("Order already has an id; it has been submitted before.")
        order.order_id = next(self._order_ids)

        if order.side != Side.BUY and order.side != Side.SELL:
            raise TypeError(f"Order must be a Buy or Sell order, received {order.order_type} order.")

        # match the order if possible
        trades = self.matcher.match(order)

        # trade is not completely fufilled
        if order.quantity > 0:

            # only add remaining order to book if limit order, rest of market order gets cancelled.
            if order.order_type == OrderType.LIMIT and order.time_in_force == TimeInForce.DAY:
                self._rest(order)

        return trades

    def _rest(self, order: Order): 
        if order.side == Side.BUY:
            self.buy_book.add_order(order)
        elif order.side == Side.SELL:
            self.sell_book.add_order(order)
        else:
            raise TypeError(f"Order must be a Buy or Sell order, received {order.order_type} order.")
    
        
    def add_orders(self, orders: list[Order]):
        ''' Adds multiple orders to the book '''

        if not isinstance(orders, list):
            raise TypeError("Orders must be provided as a list.")
        
        if not orders:
            print("No orders provided to add.")
            return

        if self.state == BookState.CLOSED:
            print(f"Cannot add orders. Order book {self.name} is Closed.")
            return
        
        for order in orders:
            self.add_order(order)

    def _clear_book(self):
        ''' Clears all orders from both sides of the book '''
        self.buy_book._clear_book()
        self.sell_book._clear_book()
        print(f"Cleared all orders from order book {self.name}.")