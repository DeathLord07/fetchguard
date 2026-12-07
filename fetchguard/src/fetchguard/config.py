"""User configuration loading and validation.

Handles TOML-based configuration for FetchGuard settings such as
default maximum download size, timeouts, and policy enforcement.

Uses platformdirs for user data/config paths.
"""

from __future__ import annotations

import os
from pathlib import Path

try:
    import tomllib
except ImportError:
    import tomli as tomllib  # Python 3.11+ has tomllib built-in


def get_config_dir() -> Path:
    """Get the platform-appropriate configuration directory.

    Uses platformdirs logic implemented manually to avoid unnecessary
    dependency for this simple use case.

    Returns:
        Path to the configuration directory.
    """
    # Platform-specific config directories
    if os.name == "nt":  # Windows
        base = os.environ.get("APPDATA", os.path.expanduser("~/.fetchguard"))
    else:  # macOS and Linux
        base = os.environ.get(
            "XDG_CONFIG_HOME",
            os.path.expanduser("~/.config"),
        )
    config_dir = Path(base) / "fetchguard"
    config_dir.mkdir(parents=True, exist_ok=True)
    return config_dir


def get_config_path() -> Path:
    """Get the path to the configuration file.

    Returns:
        Path to the config TOML file.
    """
    return get_config_dir() / "config.toml"


def load_config() -> Dict[str, Any]:
    """Load FetchGuard configuration from the config file.

    Returns:
        Dictionary of configuration values. Defaults are returned
        if the config file does not exist or is malformed.
    """
    config_path = get_config_path()

    defaults: Dict[str, Any] = {
        "max_download_size": 1024 * 1024 * 1024,  # 1 GB
        "connect_timeout": 30.0,
        "read_timeout": 60.0,
        "overwrite_existing": False,
    }

    if not config_path.exists():
        return defaults

    try:
        with open(config_path, "rb") as f:
            config = tomllib.load(f)
        # Apply defaults for any missing keys
        for key, default_value in defaults.items():
            config.setdefault(key, default_value)
        return config
    except (tomllib.TOMLDecodeError, OSError, IOError) as e:
        # Return defaults on any config read/parse error
        print(f"Warning: Could not parse config file {config_path}: {e}", file=sys.stderr)
        return defaults


def write_config(config: Dict[str, Any]) -> None:
    """Write configuration to the config file.

    Args:
        config: Dictionary of configuration values to write.
    """
    config_path = get_config_path()
    try:
        with open(config_path, "w") as f:
            import tomllib

            # tomllib requires binary mode for reading, but for writing we
            # can use a simple format. Let's just write key-value pairs.
            for key, value in config.items():
                if isinstance(value, bool):
                    f.write(f"{key} = {'true' if value else 'false'}\n")
                elif isinstance(value, (int, float)):
                    f.write(f"{key} = {value}\n")
                else:
                    f.write(f'{key} = "{value}"\n')
    except OSError as e:
        print(f"Warning: Could not write config file {config_path}: {e}", file=sys.stderr)