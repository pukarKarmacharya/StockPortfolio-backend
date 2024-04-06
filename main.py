from fastapi import FastAPI
import uvicorn
from portfolio.routers.arch_router import ArchRouter
from portfolio.routers.database_router import DatabaseRouter
from portfolio import controllers, usecases, repos, routers
from portfolio.domain import repos as repo_interfaces
from portfolio.core.injector import Injector, Registrant


def create_app() -> FastAPI:
    app = FastAPI(title="Architecture", debug=True)

    app.include_router(ArchRouter)
    app.include_router(DatabaseRouter)

    Injector.init(
        app,
        modules=[routers],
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
