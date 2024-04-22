from enum import Enum


class BuyType(Enum):
    SecondaryMarket = "secondary_market"
    IPO = "ipo"
    Bonus = "bonus"
    Right = "right"
    Auction = "auction"
