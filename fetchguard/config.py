"""User configuration loading and validation.

Handles TOML-based configuration for FetchGuard settings such as
default maximum download size, timeouts, and policy enforcement.

Uses platformdirs for user data/config paths.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Any, Dict

try:
    import tomllib
except ImportError:
    import tomli as tomllib  # Python 3.11+ has tomllib built-in


def get_config_dir() -> Path:
    """Get the platform-appropriate configuration directory."""
    if os.name == "nt":
        base = os.environ.get("APPDATA", os.path.expanduser("~/.fetchguard"))
    else:
        base = os.environ.get(
            "XDG_CONFIG_HOME",
            os.path.expanduser("~/.config"),
        )
    config_dir = Path(base) / "fetchguard"
    config_dir.mkdir(parents=True, exist_ok=True)
    return config_dir


def get_config_path() -> Path:
    """Get the path to the configuration file."""
    return get_config_dir() / "config.toml"


def load_config() -> Dict[str, Any]:
    """Load FetchGuard configuration from the config file."""
    config_path = get_config_path()

    defaults: Dict[str, Any] = {
        "max_download_size": 1024 * 1024 * 1024,
        "connect_timeout": 30.0,
        "read_timeout": 60.0,
        "overwrite_existing": False,
    }

    if not config_path.exists():
        return defaults

    try:
        with open(config_path, "rb") as file:
            config = tomllib.load(file)
        for key, default_value in defaults.items():
            config.setdefault(key, default_value)
        return config
    except (tomllib.TOMLDecodeError, OSError, IOError) as error:
        print(
            f"Warning: Could not parse config file {config_path}: {error}",
            file=sys.stderr,
        )
        return defaults


def write_config(config: Dict[str, Any]) -> None:
    """Write configuration to the config file."""
    config_path = get_config_path()
    try:
        with open(config_path, "w") as file:
            for key, value in config.items():
                if isinstance(value, bool):
                    file.write(f"{key} = {'true' if value else 'false'}\n")
                elif isinstance(value, (int, float)):
                    file.write(f"{key} = {value}\n")
                else:
                    file.write(f'{key} = "{value}"\n')
    except OSError as error:
        print(
            f"Warning: Could not write config file {config_path}: {error}",
            file=sys.stderr,
        )
