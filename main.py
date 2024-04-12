import uvicorn
from fastapi import FastAPI

from portfolio import controllers, usecases
from portfolio.api import v1
from portfolio.api.v1 import routers_v1
from portfolio.core.injector import Injector, Registrant
from portfolio.domain import repos as repo_interfaces
from portfolio.infra import repos


def create_app() -> FastAPI:
    app = FastAPI(title="Stock Portfolio API", debug=True)

    for route in routers_v1:
        app.include_router(route, prefix="/v1")

    Injector.init(
        app,
        modules=[v1],
        interfaces=[
            Registrant(repo_interfaces, "*Repo"),
        ],
        factories=[
            Registrant(controllers, "*Controller"),
            Registrant(usecases, "*Usecase"),
        ],
        singletons=[
            Registrant(repos, "*Repo"),
        ],
        env="local",
    )

    return app


app = create_app()


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
