from typing import Annotated
from fastapi import APIRouter
from fastapi.responses import JSONResponse
from wireup import Wire
from portfolio.controllers.arch_controller import ArchController

ArchRouter = APIRouter(prefix="/arch")


@ArchRouter.get("/name")
def get_architecture_name(
    controller: Annotated[ArchController, Wire()],
) -> JSONResponse:
    return {"name": controller.get_name()}
