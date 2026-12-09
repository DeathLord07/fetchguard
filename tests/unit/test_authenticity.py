"""Unit tests for FetchGuard authenticity verification module."""

import os
import tempfile

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization

from fetchguard.authenticity import (
    AuthenticityError,
    load_keyring,
    load_public_key,
    verify_file_signature,
    verify_file_signature_against_keyring,
    verify_signature,
)


def create_keypair():
    """Generate a test Ed25519 key pair."""
    private_key = Ed25519PrivateKey.generate()
    public_key = private_key.public_key()
    return private_key, public_key


def test_load_public_key_valid():
    """Test loading a valid public key."""
    private_key, public_key = create_keypair()
    pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    fd, path = tempfile.mkstemp(suffix=".pem")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(pem)
        loaded = load_public_key(path)
        assert loaded is not None
        assert isinstance(loaded, type(public_key))
    finally:
        os.unlink(path)


def test_load_public_key_invalid():
    """Test loading an invalid public key."""
    fd, path = tempfile.mkstemp(suffix=".pem")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(b"not a valid key")
        try:
            load_public_key(path)
            assert False, "Should have raised AuthenticityError"
        except AuthenticityError:
            pass
    finally:
        os.unlink(path)
def test_load_keyring_valid():
    """Test loading a valid keyring."""
    private_key, public_key = create_keypair()
    pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    keyring_data = {"keys": {"test-key": pem.decode("utf-8")}}
    fd, path = tempfile.mkstemp(suffix=".json")
    try:
        with os.fdopen(fd, "w") as f:
            f.write(__import__("json").dumps(keyring_data))
        keyring = load_keyring(path)
        assert "test-key" in keyring
        assert isinstance(keyring["test-key"], type(public_key))
    finally:
        os.unlink(path)


def test_load_keyring_invalid_json():
    """Test loading an invalid JSON keyring."""
    fd, path = tempfile.mkstemp(suffix=".json")
    try:
        with os.fdopen(fd, "w") as f:
            f.write("not valid json")
        try:
            load_keyring(path)
            assert False, "Should have raised AuthenticityError"
        except AuthenticityError:
            pass
    finally:
        os.unlink(path)


def test_verify_signature_valid():
    """Test verifying a valid signature."""
    private_key, public_key = create_keypair()
    data = b"Hello, FetchGuard!"
    signature = private_key.sign(data)
    assert verify_signature(public_key, signature, data) is True


def test_verify_signature_invalid():
    """Test verifying an invalid signature."""
    private_key, public_key = create_keypair()
    data = b"Hello, FetchGuard!"
    wrong_data = b"Wrong data!"
    signature = private_key.sign(wrong_data)
    assert verify_signature(public_key, signature, data) is False


def test_verify_file_signature_valid():
    """Test verifying a file with a valid signature."""
    private_key, public_key = create_keypair()
    data = b"Hello, FetchGuard!"
    fd_data, path_data = tempfile.mkstemp(suffix=".bin")
    fd_sig, path_sig = tempfile.mkstemp(suffix=".sig")
    try:
        with os.fdopen(fd_data, "wb") as f:
            f.write(data)
        signature = private_key.sign(data)
        with os.fdopen(fd_sig, "wb") as f:
            f.write(signature)
        assert verify_file_signature(public_key, path_sig, path_data) is True
    finally:
        os.unlink(path_data)
        os.unlink(path_sig)


def test_verify_file_signature_invalid():
    """Test verifying a file with an invalid signature."""
    private_key, public_key = create_keypair()
    data = b"Hello, FetchGuard!"
    fd_data, path_data = tempfile.mkstemp(suffix=".bin")
    fd_sig, path_sig = tempfile.mkstemp(suffix=".sig")
    try:
        with os.fdopen(fd_data, "wb") as f:
            f.write(data)
        signature = private_key.sign(b"different data")
        with os.fdopen(fd_sig, "wb") as f:
            f.write(signature)
        assert verify_file_signature(public_key, path_sig, path_data) is False
    finally:
        os.unlink(path_data)
        os.unlink(path_sig)
def test_verify_file_signature_against_keyring_valid():
    """Test verifying a file against a keyring key."""
    private_key, public_key = create_keypair()
    data = b"Hello, FetchGuard!"
    fd_data, path_data = tempfile.mkstemp(suffix=".bin")
    fd_sig, path_sig = tempfile.mkstemp(suffix=".sig")
    fd_ring, path_ring = tempfile.mkstemp(suffix=".json")
    try:
        with os.fdopen(fd_data, "wb") as f:
            f.write(data)
        signature = private_key.sign(data)
        with os.fdopen(fd_sig, "wb") as f:
            f.write(signature)
        pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        )
        import json as json_mod
        keyring_data = {"keys": {"test-key": pem.decode("utf-8")}}
        with os.fdopen(fd_ring, "w") as f:
            f.write(json_mod.dumps(keyring_data))
        keyring = load_keyring(path_ring)
        is_valid, key_id = verify_file_signature_against_keyring(
            keyring, "test-key", path_sig, path_data
        )
        assert is_valid is True
        assert key_id == "test-key"
    finally:
        os.unlink(path_data)
        os.unlink(path_sig)
        os.unlink(path_ring)


def test_verify_file_signature_against_keyring_invalid():
    """Test verifying a file against a keyring with wrong key."""
    private_key, public_key = create_keypair()
    data = b"Hello, FetchGuard!"
    fd_data, path_data = tempfile.mkstemp(suffix=".bin")
    fd_sig, path_sig = tempfile.mkstemp(suffix=".sig")
    fd_ring, path_ring = tempfile.mkstemp(suffix=".json")
    try:
        with os.fdopen(fd_data, "wb") as f:
            f.write(data)
        wrong_private, wrong_public = create_keypair()
        signature = wrong_private.sign(data)
        with os.fdopen(fd_sig, "wb") as f:
            f.write(signature)
        pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        )
        import json as json_mod
        keyring_data = {"keys": {"test-key": pem.decode("utf-8")}}
        with os.fdopen(fd_ring, "w") as f:
            f.write(json_mod.dumps(keyring_data))
        keyring = load_keyring(path_ring)
        is_valid, key_id = verify_file_signature_against_keyring(
            keyring, "test-key", path_sig, path_data
        )
        assert is_valid is False
        assert key_id is None
    finally:
        os.unlink(path_data)
        os.unlink(path_sig)
        os.unlink(path_ring)


def test_verify_file_signature_key_not_found():
    """Test verifying with a key ID not in the keyring."""
    private_key, public_key = create_keypair()
    data = b"Hello, FetchGuard!"
    fd_data, path_data = tempfile.mkstemp(suffix=".bin")
    fd_sig, path_sig = tempfile.mkstemp(suffix=".sig")
    fd_ring, path_ring = tempfile.mkstemp(suffix=".json")
    try:
        with os.fdopen(fd_data, "wb") as f:
            f.write(data)
        signature = private_key.sign(data)
        with os.fdopen(fd_sig, "wb") as f:
            f.write(signature)
        pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        )
        import json as json_mod
        keyring_data = {"keys": {"other-key": pem.decode("utf-8")}}
        with os.fdopen(fd_ring, "w") as f:
            f.write(json_mod.dumps(keyring_data))
        keyring = load_keyring(path_ring)
        is_valid, key_id = verify_file_signature_against_keyring(
            keyring, "missing-key", path_sig, path_data
        )
        assert is_valid is False
        assert key_id is None
    finally:
        os.unlink(path_data)
        os.unlink(path_sig)
        os.unlink(path_ring)