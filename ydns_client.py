#!/usr/bin/env python3
"""
YDNS Dynamic DNS Client

A simple client to update DNS records via the YDNS API.
"""

import argparse
import configparser
import os
import sys
import requests


class YDNSClient:
    """Client for updating YDNS DNS records."""
    
    API_BASE_URL = "https://ydns.io/api/v1"
    
    # YDNS API response codes
    RESPONSE_OK = "ok"
    RESPONSE_GOOD = "good"
    VALID_RESPONSES = {"ok", "good"}
    
    def __init__(self, username, password):
        """
        Initialize the YDNS client.
        
        Args:
            username: YDNS API username
            password: YDNS API password
        """
        self.username = username
        self.password = password
        self.auth = (username, password)
    
    def get_current_ip(self):
        """
        Get the current public IP address.
        
        Returns:
            str: The current public IP address, or None on error
        """
        try:
            response = requests.get(f"{self.API_BASE_URL}/ip", timeout=10)
            response.raise_for_status()
            return response.text.strip()
        except requests.RequestException as e:
            print(f"Error getting current IP: {e}", file=sys.stderr)
            return None
    
    def update_host(self, host, ip=None):
        """
        Update a DNS host record.
        
        Args:
            host: The hostname to update (e.g., 'myhost.ydns.io')
            ip: Optional IP address to set. If None, uses the current public IP.
        
        Returns:
            bool: True if update was successful, False otherwise
        """
        params = {'host': host}
        if ip is not None:
            params['ip'] = ip
        
        try:
            response = requests.get(
                f"{self.API_BASE_URL}/update",
                params=params,
                auth=self.auth,
                timeout=10
            )
            response.raise_for_status()
            
            result = response.text.strip()
            # YDNS API returns "ok" or "good" (possibly with additional info) on successful update
            result_code = result.split()[0] if result else ""
            if result_code in self.VALID_RESPONSES or result in self.VALID_RESPONSES:
                print(f"Successfully updated {host}")
                if ip is not None:
                    print(f"IP set to: {ip}")
                else:
                    print("IP set to current public IP")
                return True
            else:
                print(f"Update returned: {result}", file=sys.stderr)
                return False
                
        except requests.RequestException as e:
            print(f"Error updating host: {e}", file=sys.stderr)
            return False


def load_config(config_file):
    """
    Load configuration from a file.
    
    Args:
        config_file: Path to the configuration file
    
    Returns:
        dict: Configuration dictionary with keys: username, password, host
        None: If file doesn't exist or is invalid
    """
    if not os.path.exists(config_file):
        return None
    
    config = configparser.ConfigParser()
    try:
        config.read(config_file)
    except configparser.Error as e:
        print(f"Warning: Error parsing config file: {e}", file=sys.stderr)
        return None
    
    if 'ydns' not in config:
        print(f"Warning: Config file missing [ydns] section", file=sys.stderr)
        return None
    
    return {
        'username': config['ydns'].get('username'),
        'password': config['ydns'].get('password'),
        'host': config['ydns'].get('host')
    }


def main():
    """Main entry point for the YDNS client."""
    parser = argparse.ArgumentParser(
        description='YDNS Dynamic DNS Client - Update your DNS records automatically'
    )
    parser.add_argument(
        '-u', '--username',
        help='YDNS API username'
    )
    parser.add_argument(
        '-p', '--password',
        help='YDNS API password'
    )
    parser.add_argument(
        '-H', '--host',
        help='Hostname to update (e.g., myhost.ydns.io)'
    )
    parser.add_argument(
        '-i', '--ip',
        help='IP address to set (optional, uses current public IP if not specified)'
    )
    parser.add_argument(
        '-c', '--config',
        default='config.ini',
        help='Configuration file path (default: config.ini)'
    )
    parser.add_argument(
        '--get-ip',
        action='store_true',
        help='Display current public IP and exit'
    )
    
    args = parser.parse_args()
    
    # Load config file if it exists
    config = load_config(args.config)
    
    # Use command line args, fall back to config file
    username = args.username or (config and config.get('username'))
    password = args.password or (config and config.get('password'))
    host = args.host or (config and config.get('host'))
    
    # Create client
    if not username or not password:
        print("Error: Username and password are required.", file=sys.stderr)
        print("Provide them via command line or in a config file.", file=sys.stderr)
        sys.exit(1)
    
    client = YDNSClient(username, password)
    
    # Handle --get-ip flag
    if args.get_ip:
        ip = client.get_current_ip()
        if ip:
            print(f"Current public IP: {ip}")
            sys.exit(0)
        else:
            sys.exit(1)
    
    # Update host
    if not host:
        print("Error: Host is required for update.", file=sys.stderr)
        print("Provide it via -H/--host or in config file.", file=sys.stderr)
        sys.exit(1)
    
    success = client.update_host(host, args.ip)
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
