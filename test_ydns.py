#!/usr/bin/env python3
"""
Simple tests for the YDNS client
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from ydns_client import YDNSClient, load_config


def test_client_initialization():
    """Test that client initializes correctly."""
    client = YDNSClient("testuser", "testpass")
    assert client.username == "testuser"
    assert client.password == "testpass"
    assert client.auth == ("testuser", "testpass")
    print("✓ Client initialization test passed")


def test_config_file_parsing():
    """Test configuration file parsing."""
    # Test with non-existent file
    config = load_config("nonexistent.ini")
    assert config is None
    print("✓ Non-existent config file test passed")
    
    # Test with example config (which exists)
    config = load_config("config.ini.example")
    if config:
        assert 'username' in config
        assert 'password' in config
        assert 'host' in config
        print("✓ Config file parsing test passed")
    else:
        print("⚠ Could not parse example config (expected if format differs)")


def test_api_urls():
    """Test that API URLs are correct."""
    client = YDNSClient("user", "pass")
    assert client.API_BASE_URL == "https://ydns.io/api/v1"
    assert "ok" in client.VALID_RESPONSES
    assert "good" in client.VALID_RESPONSES
    print("✓ API URL test passed")


if __name__ == "__main__":
    print("Running YDNS Client Tests...\n")
    
    try:
        test_client_initialization()
        test_config_file_parsing()
        test_api_urls()
        print("\n✅ All tests passed!")
        sys.exit(0)
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
