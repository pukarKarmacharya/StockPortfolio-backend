from abc import abstractmethod
from datetime import datetime
from uuid import UUID

from portfolio.core.db_repo import DbRepo
from portfolio.core.enums.buy_type import BuyType
from portfolio.core.enums.capital_gain_tax import CapitalGain
from portfolio.domain.entities.stock_entity import (
    BalanceListEntity,
    BoughtListEntity,
    SoldListEntity,
    StockListEntity,
    StoplossListEntity,
)


class StockRepo(DbRepo):
    @abstractmethod
    async def create_stock(
        self,
        user_id: UUID,
        symbol: str,
        name: str,
        sector: str,
    ) -> None:
        """
        Create stock

        Args:
            symbol (str): stock symbol
            sector (str): stock sector
            name (str): stock name
        """

    @abstractmethod
    async def buy_stock(
        self,
        user_id: UUID,
        paid_price: float,
        date: datetime,
        qty: int,
        type: BuyType,
        stock_id: UUID,
        portfolio_id: UUID,
    ) -> None:
        """
        Buy stock

        Args:
            price (float): stock price
            date (datetime): stock date
            qty (int): stock quantity
            type (str): stock type
            stock_id (UUID): stock id
            portfolio_id (UUID): portfolio id
        """

    @abstractmethod
    async def sell_stock(
        self,
        user_id: UUID,
        price: float,
        date: datetime,
        qty: int,
        capital_gain_tax: CapitalGain,
        wacc: float,
        stock_id: UUID,
        portfolio_id: UUID,
    ) -> None:
        """
        Sell stock

        Args:
            price (float): stock price
            date (datetime): stock date
            qty (int): stock quantity
            capital_gain_tax (CapitalGain): stock capital_gain_tax
            wacc (float): stock wacc
            stock_id (UUID): stock id
            portfolio_id (UUID): portfolio id
        """

    @abstractmethod
    async def set_target(self, user_id: UUID, target: float, stock_id: UUID, portfolio_id: UUID) -> None:
        """
        Set target

        Args:
            target (float): stock target
            stock_id (UUID): stock id
            portfolio_id (UUID): portfolio id
        """

    @abstractmethod
    async def set_stoploss(self, user_id: UUID, risk_reward: float, stock_id: UUID, portfolio_id: UUID) -> None:
        """
        Set stoploss

        Args:
            risk_reward (float): stock risk_reward
            stock_id (UUID): stock id
            portfolio_id (UUID): portfolio id
        """

    @abstractmethod
    async def get_stock(self, user_id: UUID) -> StockListEntity:
        """
        Get stock

        Args:
            stock_id (UUID): stock id
        """

    @abstractmethod
    async def get_bought_stocks_by_portfolio(self, user_id: UUID, portfolio_id: UUID) -> BoughtListEntity:
        """
        Get bought stocks by portfolio

        Args:
            portfolio_id (UUID): portfolio id
        """

    @abstractmethod
    async def get_wacc(self, user_id: UUID, stock_id: UUID, portfolio_id: UUID) -> float:
        """
        Get weighted average cost of capital

        Args:
            stock_id (UUID): stock id
            portfolio_id (UUID): portfolio id
        """

    @abstractmethod
    async def get_sold_stocks_by_portfolio(self, user_id: UUID, portfolio_id: UUID) -> SoldListEntity:
        """
        Get sold stocks by portfolio

        Args:
            portfolio_id (UUID): portfolio id
        """

    @abstractmethod
    async def get_balance_by_portfolio(self, user_id: UUID, portfolio_id: UUID) -> BalanceListEntity:
        """
        Get balance by portfolio

        Args:
            portfolio_id (UUID): portfolio id
        """

    @abstractmethod
    async def get_stoploss(self, user_id: UUID, portfolio_id: UUID) -> StoplossListEntity:
        """
        Get stoploss

        Args:
            portfolio_id (UUID): portfolio id
        """
