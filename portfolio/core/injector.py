from types import ModuleType
from typing import Any, Generator

import yaml
from fastapi import FastAPI
from fastapi.routing import APIRoute
from pyaml_env import parse_config
from wireup import ServiceLifetime, container, warmup_container
from wireup.import_util import _find_classes_in_module
from wireup.integration.util import is_view_using_container


class Registrant:
    def __init__(self, module: ModuleType, pattern: str = "*") -> None:
        self.module = module
        self.pattern = pattern

    def _register(self, lifetime: ServiceLifetime):
        klass: type[Any]
        for klass in self._find_classes():
            container.register(klass, lifetime=lifetime)

    def _abstract(self):
        klass: type[Any]
        for klass in self._find_classes():
            container.abstract(klass)

    def _find_classes(self) -> Generator[type[Any], None, None]:
        return _find_classes_in_module(self.module, self.pattern)


class Injector:
    @staticmethod
    def init(
        app: FastAPI,
        modules: list[ModuleType],
        interfaces: list[Registrant],
        factories: list[Registrant],
        singletons: list[Registrant],
        env: str,
    ) -> "Injector":
        return Injector(app, modules, interfaces, factories, singletons, env)

    def __init__(
        self,
        app: FastAPI,
        modules: list[ModuleType],
        interfaces: list[Registrant],
        factories: list[Registrant],
        singletons: list[Registrant],
        env: str,
    ) -> None:
        configs = parse_config(f"configs/{env}.yaml", loader=yaml.UnsafeLoader)
        container.params.update(configs)

        warmup_container(container, modules)

        for registrant in interfaces:
            registrant._abstract()

        for registrant in factories:
            registrant._register(ServiceLifetime.TRANSIENT)

        for registrant in singletons:
            registrant._register(ServiceLifetime.SINGLETON)

        for route in app.routes:
            if isinstance(route, APIRoute) and self._has_dependent_container(route):
                route.dependant.call = container.autowire(route.dependant.call)

        print("Container initialized")

    def _has_dependent_container(self, route: APIRoute) -> bool:
        callable_dependent = route.dependant.call

        return callable_dependent and is_view_using_container(container, callable_dependent)
