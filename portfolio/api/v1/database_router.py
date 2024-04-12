from typing import Annotated
from fastapi import APIRouter
from fastapi.responses import JSONResponse
from wireup import Wire
from portfolio.controllers.database_controller import DatabaseController

DatabaseRouter = APIRouter(prefix="/database")


@DatabaseRouter.get("/config")
async def get_database_config(
    database_config: Annotated[DatabaseController, Wire()],
) -> JSONResponse:
    return {"username": await database_config.get_database_config()}
