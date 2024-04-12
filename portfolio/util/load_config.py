import os

from pyaml_env import parse_config
from wireup import container

is_prod = os.getenv("ENV", "dev") == "prod"


def load_config() -> None:
    yaml_paths: list[str] = [
        "configs/common.yaml",
        f"configs/{os.getenv('ENV') or 'local'}.yaml",
    ]
    for yaml_path in yaml_paths:
        config = parse_config(yaml_path)
        container.params.update(config)
