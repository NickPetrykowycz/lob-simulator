from SideBook import BuyBook, SellBook
lazy from Trade import Trade
lazy from Order import Order, OrderType, Side

class PriceTimeMatcher():
    ''' Implements the price-time priority matching algorithm for a limit order book '''

    def __init__(self, buy_book: BuyBook, sell_book: SellBook):
        self.buy_book = buy_book
        self.sell_book = sell_book

        if not isinstance(buy_book, BuyBook):
            raise TypeError("buy_book must be an instance of BuyBook.")
        if not isinstance(sell_book, SellBook):
            raise TypeError("sell_book must be an instance of SellBook.")

    def match(self, order: Order):
        ''' Matches an incoming order against the opposite side of the book '''

        if order.order_type not in OrderType:
            raise ValueError(f"Invalid order type: {order.order_type}. Must be one of {list(OrderType)}")

        if order.side == Side.BUY:
            return self._match_buy_order(order)
        elif order.side == Side.SELL:
            return self._match_sell_order(order)
        else:
            raise ValueError(f"Invalid order side: {order.side}. Must be one of {list(Side)}.")

    def _match_buy_order(self, order: Order):
        ''' Matches a buy order against the sell book '''
        
        # return a list of trades (TODO: Think of a better way of returning trade objects)
        trades = []

        if order.order_type == OrderType.MARKET:
            raise NotImplementedError("Market orders need matching, which isn't built yet.")

        if order.side != Side.BUY:
            raise ValueError(f"Expected a buy order, got {order.side}.")          

        while order.quantity > 0:
            # get the best sell order from the sell book        
            best_sell_order = self.sell_book.get_best_order()

            # case 1: there are no sell orders to match with this buy order
            if not best_sell_order or order.price < best_sell_order.price:
                print(f"No sell orders available to match. Adding buy order {order.price} @ {order.quantity} to Buy Book.")
                self.buy_book.add_order(order)
                return trades

            # case 2: there is at least 1 match for this buy order and a trade can occur
            elif order.price >= best_sell_order.price:

                #NOTE: this value is always greater than zero
                trade_quantity = min(order.quantity, best_sell_order.quantity)

                order.quantity -= trade_quantity
                best_sell_order.quantity -= trade_quantity

                trades.append(
                    Trade(
                        price           = best_sell_order.price,
                        quantity        = trade_quantity,
                        buy_order_id    = order.order_id,
                        sell_order_id   = best_sell_order.order_id,
                        aggressor_side  = Side.BUY
                    )
                )

                # remove the sell order if its fufilled
                if best_sell_order.quantity == 0:
                    print(f"Sell order {best_sell_order.order_id} fufilled.")
                    self.sell_book.remove_order(best_sell_order)

                # stop executing the buy order if its fufilled
                if order.quantity == 0:
                    print(f"Buy order {order.order_id} fufilled.")
        
        return trades

    def _match_sell_order(self, order: Order):
        ''' Matches a sell order against the buy book '''

        trades = []

        if order.order_type == OrderType.MARKET:
            raise NotImplementedError("Market orders need matching, which isn't built yet.")

        if order.side != Side.SELL:
            raise ValueError(f"Expected a sell order, got {order.side}.")          

        while order.quantity > 0:
            # get the best buy order from the buy book
            best_buy_order = self.buy_book.get_best_order()

            # case 1: there are no buy orders to match with this sell order
            if not best_buy_order or order.price > best_buy_order.price:
                print(f"No buy orders available to match. Adding sell order {order.price} @ {order.quantity} to Sell Book.")
                self.sell_book.add_order(order)
                return trades

            # case 2: there is at least 1 match for this sell order and a trade can occur
            elif order.price <= best_buy_order.price:

                #NOTE: this value is always greater than zero
                trade_quantity = min(order.quantity, best_buy_order.quantity)

                order.quantity -= trade_quantity
                best_buy_order.quantity -= trade_quantity

                trades.append(
                    Trade(
                        price           = best_buy_order.price,
                        quantity        = trade_quantity,
                        buy_order_id    = best_buy_order.order_id,
                        sell_order_id   = order.order_id,
                        aggressor_side  = Side.SELL
                    )
                )

                # remove the buy order if its fufilled
                if best_buy_order.quantity == 0:
                    print(f"Buy order {best_buy_order.order_id} fufilled.")
                    self.buy_book.remove_order(best_buy_order)

                # stop executing the sell order if its fufilled
                if order.quantity == 0:
                    print(f"Sell order {order.order_id} fufilled.")

        return trades