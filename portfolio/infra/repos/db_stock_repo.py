from datetime import datetime
from typing import override
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import contains_eager

from portfolio.core.enums.buy_type import BuyType
from portfolio.core.enums.capital_gain_tax import CapitalGain
from portfolio.domain.entities.stock_entity import (
    BalanceEntity,
    BalanceListEntity,
    BoughtEntity,
    BoughtListEntity,
    SoldEntity,
    SoldListEntity,
    StockEntity,
    StockListEntity,
    StoplossEntity,
    StoplossListEntity,
)
from portfolio.domain.repos.stock_repo import StockRepo
from portfolio.infra.models.buy_model import BuyDbModel
from portfolio.infra.models.portfolio_model import PortfolioDbModel
from portfolio.infra.models.sell_model import SellDbModel
from portfolio.infra.models.stock_model import StockDbModel
from portfolio.infra.models.stoploss_model import StopLossDbModel
from portfolio.infra.models.target_model import TargetDbModel
from portfolio.infra.models.user_model import UserDbModel


class DbStockRepo(StockRepo):
    @override
    async def create_stock(
        self,
        user_id: UUID,
        symbol: str,
        name: str,
        sector: str,
    ) -> None:
        async with self.session() as session:
            stock = StockDbModel(
                symbol=symbol,
                name=name,
                sector=sector,
            )
            session.add(stock)
            await session.commit()

    @override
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
        async with self.session() as session:
            cost_basis = paid_price * qty
            sebon_fee = cost_basis * 0.00015
            broker_com = cost_basis * 0.004
            dp_charge = 25
            total = cost_basis + sebon_fee + broker_com + dp_charge
            stock = BuyDbModel(
                paid_price=paid_price,
                date=date,
                qty=qty,
                cost_basis=cost_basis,
                sebon_fee=sebon_fee,
                broker_com=broker_com,
                dp_charge=dp_charge,
                total=total,
                wacc=total / qty,
                type=type,
                stock_id=stock_id,
                portfolio_id=portfolio_id,
            )
            session.add(stock)
            await session.commit()

    @override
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
        async with self.session() as session:
            cost_basis = price * qty
            sebon_fee = cost_basis * 0.00015
            broker_com = cost_basis * 0.004
            dp_charge = 25
            capital_gain = ((price - wacc) * qty) * 0.075
            total_amount_receivable = cost_basis - sebon_fee - broker_com - dp_charge - capital_gain
            profit_loss = total_amount_receivable - (wacc * qty)
            stock = SellDbModel(
                price=price,
                date=date,
                qty=qty,
                cost_basis=cost_basis,
                sebon_fee=sebon_fee,
                broker_com=broker_com,
                capital_gain_tax=capital_gain_tax,
                capital_gain=capital_gain,
                dp_charge=dp_charge,
                total_amount_receivable=total_amount_receivable,
                profit_loss=profit_loss,
                stock_id=stock_id,
                portfolio_id=portfolio_id,
            )
            session.add(stock)
            await session.commit()

    @override
    async def set_target(
        self,
        user_id: UUID,
        target: float,
        stock_id: UUID,
        portfolio_id: UUID,
    ) -> None:
        async with self.session() as session:
            stock = TargetDbModel(
                target=target,
                stock_id=stock_id,
                portfolio_id=portfolio_id,
            )
            session.add(stock)
            await session.commit()

    @override
    async def set_stoploss(
        self,
        user_id: UUID,
        risk_reward: float,
        stock_id: UUID,
        portfolio_id: UUID,
    ) -> None:
        async with self.session() as session:
            # model = joblib.load("portfolio/util/stoploss.pkl")
            # prediction = model.predict([values])
            # value = prediction[0][0]
            value = 1430
            stop_loss = value - ((risk_reward / 100) * value)
            stock = StopLossDbModel(
                stoploss=stop_loss,
                stock_id=stock_id,
                portfolio_id=portfolio_id,
            )
            session.add(stock)
            await session.commit()

    @override
    async def get_stock(self, user_id: UUID) -> StockListEntity:
        async with self.session() as session:
            stocks = await session.scalars(select(StockDbModel))
            return StockListEntity(data=[StockEntity.model_validate(stock, from_attributes=True) for stock in stocks])

    @override
    async def get_bought_stocks_by_portfolio(
        self,
        user_id: UUID,
        portfolio_id: UUID,
    ) -> BoughtListEntity:
        async with self.session() as session:
            query = (
                select(BuyDbModel)
                .join(BuyDbModel.stock)
                .join(BuyDbModel.portfolio)
                .options(contains_eager(BuyDbModel.stock), contains_eager(BuyDbModel.portfolio))
                .filter(UserDbModel.id == user_id)
                .filter(PortfolioDbModel.id == portfolio_id)
            )
            result = await session.scalars(query)
            return BoughtListEntity(
                data=[BoughtEntity.model_validate(bought, from_attributes=True) for bought in result]
            )

    @override
    async def get_wacc(
        self,
        user_id: UUID,
        stock_id: UUID,
        portfolio_id: UUID,
    ) -> float:
        async with self.session() as session:
            query = (
                select(BuyDbModel)
                .join(BuyDbModel.stock)
                .join(BuyDbModel.portfolio)
                .options(contains_eager(BuyDbModel.stock), contains_eager(BuyDbModel.portfolio))
                .filter(UserDbModel.id == user_id)
                .filter(StockDbModel.id == stock_id)
                .filter(PortfolioDbModel.id == portfolio_id)
            )
            result = await session.scalars(query)
            result_list = list(result)  # Convert ScalarResult to a list
            return sum([bought.wacc for bought in result_list]) / len(result_list)

    @override
    async def get_sold_stocks_by_portfolio(
        self,
        user_id: UUID,
        portfolio_id: UUID,
    ) -> SoldListEntity:
        async with self.session() as session:
            query = (
                select(SellDbModel)
                .join(SellDbModel.stock)
                .join(SellDbModel.portfolio)
                .options(contains_eager(SellDbModel.stock), contains_eager(SellDbModel.portfolio))
                .filter(UserDbModel.id == user_id)
                .filter(PortfolioDbModel.id == portfolio_id)
            )
            result = await session.scalars(query)
            return SoldListEntity(data=[SoldEntity.model_validate(sold, from_attributes=True) for sold in result])

    @override
    async def get_balance_by_portfolio(
        self,
        user_id: UUID,
        portfolio_id: UUID,
    ) -> BalanceListEntity:
        async with self.session() as session:
            bought_query = (
                select(BuyDbModel)
                .join(BuyDbModel.stock)
                .join(BuyDbModel.portfolio)
                .options(contains_eager(BuyDbModel.stock), contains_eager(BuyDbModel.portfolio))
                .filter(UserDbModel.id == user_id)
                .filter(PortfolioDbModel.id == portfolio_id)
            )
            sold_query = (
                select(SellDbModel)
                .join(SellDbModel.stock)
                .join(SellDbModel.portfolio)
                .options(contains_eager(SellDbModel.stock), contains_eager(SellDbModel.portfolio))
                .filter(UserDbModel.id == user_id)
                .filter(PortfolioDbModel.id == portfolio_id)
            )

            result_bought1 = await session.scalars(bought_query)
            result_bought2 = await session.scalars(bought_query)
            result_bought3 = await session.scalars(bought_query)

            result_sold = await session.scalars(sold_query)
            result_sold1 = await session.scalars(sold_query)
            result_sold2 = await session.scalars(sold_query)

            bought_qtys = {}
            for bought in result_bought1:
                stock_id = bought.stock.id
                qty = bought.qty
                if stock_id in bought_qtys:
                    bought_qtys[stock_id] += qty
                else:
                    bought_qtys[stock_id] = qty

            sold_qtys = {}
            for sold in result_sold1:
                stock_id = sold.stock.id
                qty = sold.qty
                if stock_id in sold_qtys:
                    sold_qtys[stock_id] += qty
                else:
                    sold_qtys[stock_id] = qty

            bought_total = {}
            for bought in result_bought2:
                stock_id = bought.stock.id
                total = bought.total
                if stock_id in bought_total:
                    bought_total[stock_id] += total
                else:
                    bought_total[stock_id] = total

            sold_total = {}
            for sold in result_sold2:
                stock_id = sold.stock.id
                total = sold.total_amount_receivable
                if stock_id in sold_total:
                    sold_total[stock_id] += total
                else:
                    sold_total[stock_id] = total

            sold_profit_loss = {}
            for sold in result_sold:
                stock_id = sold.stock.id
                profit_loss = sold.profit_loss
                if stock_id in sold_profit_loss:
                    sold_profit_loss[stock_id] += profit_loss
                else:
                    sold_profit_loss[stock_id] = profit_loss

            return BalanceListEntity(
                data=[
                    BalanceEntity.model_validate(
                        {
                            "id": bought.stock.id,
                            "symbol": bought.stock.symbol,
                            "qty": bought_qtys.get(bought.stock.id, 1) - sold_qtys.get(bought.stock.id, 1),
                            "wacc": (bought_total.get(bought.stock.id, 1) - sold_total.get(bought.stock.id, 1))
                            / (bought_qtys.get(bought.stock.id, 1) - sold_qtys.get(bought.stock.id, 1)),
                            "total": bought_total.get(bought.stock.id, 1) - sold_total.get(bought.stock.id, 1),
                            "profit_loss": sold_profit_loss.get(bought.stock.id, 1),
                        },
                        from_attributes=True,
                    )
                    for bought in result_bought3
                ]
            )

    @override
    async def get_stoploss(
        self,
        user_id: UUID,
        portfolio_id: UUID,
    ) -> StoplossListEntity:
        async with self.session() as session:
            query = (
                select(StopLossDbModel)
                .join(StopLossDbModel.stock)
                .join(StopLossDbModel.portfolio)
                .options(contains_eager(StopLossDbModel.stock), contains_eager(StopLossDbModel.portfolio))
                .filter(UserDbModel.id == user_id)
                .filter(PortfolioDbModel.id == portfolio_id)
            )
            result = await session.scalars(query)
            return StoplossListEntity(
                data=[StoplossEntity.model_validate(stoploss, from_attributes=True) for stoploss in result]
            )
