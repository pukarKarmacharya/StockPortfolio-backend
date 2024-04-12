from typing import override
from portfolio.domain.repos.arch_repo import ArchRepo


class RemoteArchRepo(ArchRepo):
    @override
    def get_name(self) -> str:
        return "Architecture"
