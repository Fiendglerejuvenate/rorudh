# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Smoke tests for the stock-picker project.

The package-level tests under ``stock-picker/tests/`` cover factor maths and
scoring behaviour; they need pandas/numpy. These tests deliberately stay
dependency-light so they also guard the parts that break silently: the shipped
config file and the repository layout.
"""

from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
PKG_ROOT = REPO_ROOT / "stock-picker"
CONFIG_PATH = PKG_ROOT / "config.yaml"

# The seven dimensions that make up the composite score.
TOP_LEVEL_DIMENSIONS = (
    "fundamental",
    "technical",
    "capital_flow",
    "industry",
    "news",
    "catalyst",
    "market_regime",
)


def test_package_directory_exists() -> None:
    assert PKG_ROOT.is_dir(), f"expected package directory at {PKG_ROOT}"


def test_config_file_exists() -> None:
    assert CONFIG_PATH.is_file(), f"expected config at {CONFIG_PATH}"


def test_config_is_valid_yaml_mapping() -> None:
    data = yaml.safe_load(CONFIG_PATH.read_text(encoding="utf-8"))
    assert isinstance(data, dict), "config.yaml must parse to a mapping"
    assert data, "config.yaml must not be empty"


def test_dimension_weights_sum_to_one() -> None:
    """The seven dimension weights decide how scores are fused; they must sum to 1."""
    data = yaml.safe_load(CONFIG_PATH.read_text(encoding="utf-8"))
    weights = data.get("weights")
    assert isinstance(weights, dict) and weights, "config.yaml must define a weights section"

    missing = [name for name in TOP_LEVEL_DIMENSIONS if name not in weights]
    assert not missing, f"missing dimension weights: {missing}"

    total = sum(float(weights[name]) for name in TOP_LEVEL_DIMENSIONS)
    assert abs(total - 1.0) < 1e-6, f"dimension weights must sum to 1.0, got {total}"


def test_sub_weights_sum_to_one() -> None:
    """Every ``*_sub`` group breaks a dimension into factors and must also sum to 1."""
    data = yaml.safe_load(CONFIG_PATH.read_text(encoding="utf-8"))
    weights = data.get("weights", {})

    sub_groups = {k: v for k, v in weights.items() if k.endswith("_sub") and isinstance(v, dict)}
    assert sub_groups, "expected at least one *_sub weight group"

    for name, group in sub_groups.items():
        total = sum(float(v) for v in group.values())
        assert abs(total - 1.0) < 1e-6, f"{name} weights must sum to 1.0, got {total}"
