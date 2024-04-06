from portfolio.usecases.arch_usecase import ArchUsecase


class ArchController:
    def __init__(self, usecase: ArchUsecase):
        self.usecase = usecase

    def get_name(self) -> str:
        return self.usecase.get_name()
