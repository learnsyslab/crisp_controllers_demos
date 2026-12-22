"""Check that the controller configs are consistent."""

from pathlib import Path

import pytest
import yaml

CONFIG_DIR = Path(__file__).parents[1] / "config"


@pytest.mark.parametrize(
    "config_file",
    sorted(CONFIG_DIR.glob("*/*controllers.yaml")),
    ids=lambda path: str(path.relative_to(CONFIG_DIR)),
)
def test_joint_trajectory_controller_gains(config_file: Path):
    """Gains of unknown joints are ignored and missing gains default to zero."""
    (config,) = yaml.safe_load(config_file.read_text()).values()
    parameters = config["joint_trajectory_controller"]["ros__parameters"]

    assert sorted(parameters["gains"]) == sorted(parameters["joints"])
