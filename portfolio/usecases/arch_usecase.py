from portfolio.domain.repos.arch_repo import ArchRepo


class ArchUsecase:
    def __init__(self, repo: ArchRepo):
        self.repo = repo

    def get_name(self) -> str:
        return self.repo.get_name()
