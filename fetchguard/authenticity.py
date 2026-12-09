"""Authenticity verification using cryptographic signatures.

Uses the `cryptography` library for Ed25519 signature verification.
Does not implement cryptographic algorithms from scratch.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey


class AuthenticityError(Exception):
    """Raised when authenticity verification fails."""


def load_public_key(key_path: str) -> Ed25519PublicKey:
    """Load an Ed25519 public key from a PEM file.

    Args:
        key_path: Path to the PEM-encoded public key file.

    Returns:
        An Ed25519PublicKey instance.

    Raises:
        AuthenticityError: If the key file cannot be read or parsed.
    """
    try:
        with open(key_path, "rb") as f:
            data = f.read()
    except OSError as error:
        raise AuthenticityError(f"Cannot read key file {key_path}: {error}") from error

    try:
        public_key = serialization.load_pem_public_key(data)
    except Exception as error:
        raise AuthenticityError(
            f"Invalid public key in {key_path}: {error}"
        ) from error

    if not isinstance(public_key, Ed25519PublicKey):
        raise AuthenticityError(
            f"Key in {key_path} is not an Ed25519 public key"
        )

    return public_key


def load_keyring(keyring_path: str) -> dict[str, Ed25519PublicKey]:
    """Load a keyring from a JSON file.

    The keyring JSON format:
    {
        "keys": {
            "key_id_1": "-----BEGIN PUBLIC KEY-----\\n...\\n-----END PUBLIC KEY-----\\n",
            "key_id_2": "-----BEGIN PUBLIC KEY-----\\n...\\n-----END PUBLIC KEY-----\\n"
        }
    }

    Args:
        keyring_path: Path to the keyring JSON file.

    Returns:
        Dictionary mapping key IDs to Ed25519PublicKey objects.

    Raises:
        AuthenticityError: If the keyring file cannot be read or parsed.
    """
    try:
        with open(keyring_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except OSError as error:
        raise AuthenticityError(
            f"Cannot read keyring file {keyring_path}: {error}"
        ) from error
    except json.JSONDecodeError as error:
        raise AuthenticityError(
            f"Invalid JSON in keyring {keyring_path}: {error}"
        ) from error

    keys_dict = data.get("keys", {})
    if not isinstance(keys_dict, dict):
        raise AuthenticityError(
            f"Invalid keyring format: 'keys' must be a dictionary"
        )

    keys: dict[str, Ed25519PublicKey] = {}
    for key_id, pem_str in keys_dict.items():
        if not isinstance(pem_str, str):
            raise AuthenticityError(
                f"Invalid key entry for '{key_id}': expected string"
            )
        try:
            public_key = serialization.load_pem_public_key(
                pem_str.encode("utf-8")
            )
        except Exception as error:
            raise AuthenticityError(
                f"Invalid public key for '{key_id}': {error}"
            ) from error

        if not isinstance(public_key, Ed25519PublicKey):
            raise AuthenticityError(
                f"Key '{key_id}' is not an Ed25519 public key"
            )

        keys[key_id] = public_key

    return keys


def verify_signature(
    public_key: Ed25519PublicKey,
    signature: bytes,
    data: bytes,
) -> bool:
    """Verify an Ed25519 signature against data using a public key.

    Args:
        public_key: The Ed25519 public key to verify against.
        signature: The Ed25519 signature bytes.
        data: The data that was signed.

    Returns:
        True if the signature is valid, False otherwise.
    """
    try:
        public_key.verify(signature, data)
        return True
    except InvalidSignature:
        return False


def verify_file_signature(
    public_key: Ed25519PublicKey,
    signature_path: str,
    file_path: str,
) -> bool:
    """Verify a file's Ed25519 signature.

    Args:
        public_key: The Ed25519 public key to verify against.
        signature_path: Path to the signature file.
        file_path: Path to the signed file.

    Returns:
        True if the signature is valid, False otherwise.
    """
    try:
        with open(signature_path, "rb") as f:
            signature = f.read()
    except OSError:
        return False

    try:
        with open(file_path, "rb") as f:
            data = f.read()
    except OSError:
        return False

    return verify_signature(public_key, signature, data)


def verify_file_signature_against_keyring(
    keyring: dict[str, Ed25519PublicKey],
    key_id: str,
    signature_path: str,
    file_path: str,
) -> tuple[bool, str | None]:
    """Verify a file's signature against a specific key in the keyring.

    Args:
        keyring: Dictionary mapping key IDs to public keys.
        key_id: The key ID to use for verification.
        signature_path: Path to the signature file.
        file_path: Path to the signed file.

    Returns:
        Tuple of (is_valid, key_id_or_none). If valid, returns (True, key_id).
        If invalid, returns (False, None).
    """
    if key_id not in keyring:
        return False, None

    public_key = keyring[key_id]
    is_valid = verify_file_signature(public_key, signature_path, file_path)
    return is_valid, key_id if is_valid else None