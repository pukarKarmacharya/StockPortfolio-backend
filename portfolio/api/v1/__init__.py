from fastapi import APIRouter

from portfolio.api.v1.arch_router import ArchRouter
from portfolio.api.v1.auth_router import AuthRouter
from portfolio.api.v1.database_router import DatabaseRouter
from portfolio.api.v1.portfolio_router import PortfolioRouter
from portfolio.api.v1.question_router import QuestionRouter
from portfolio.api.v1.stock_router import StockRouter
from portfolio.api.v1.watchlist_router import WatchlistRouter

routers_v1: list[APIRouter] = [
    AuthRouter,
    ArchRouter,
    DatabaseRouter,
    PortfolioRouter,
    QuestionRouter,
    StockRouter,
    WatchlistRouter,
]
