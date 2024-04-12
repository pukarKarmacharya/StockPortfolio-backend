from fastapi import APIRouter

from portfolio.api.v1.arch_router import ArchRouter
from portfolio.api.v1.auth_router import AuthRouter
from portfolio.api.v1.database_router import DatabaseRouter

routers_v1: list[APIRouter] = [
    AuthRouter,
    ArchRouter,
    DatabaseRouter,
]
