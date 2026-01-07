#!/usr/bin/env python3
"""
Example usage of the YDNS client library

This demonstrates how to use the YDNSClient class programmatically
in your own Python scripts.
"""

from ydns_client import YDNSClient


def example_basic_update():
    """Basic example: Update a host with current public IP."""
    print("Example 1: Basic update")
    print("-" * 40)
    
    # Create a client with your credentials
    client = YDNSClient(
        username="your_username",
        password="your_password"
    )
    
    # Update your host
    success = client.update_host("yourhost.ydns.io")
    
    if success:
        print("Update successful!\n")
    else:
        print("Update failed!\n")


def example_specific_ip():
    """Example: Update a host with a specific IP address."""
    print("Example 2: Update with specific IP")
    print("-" * 40)
    
    client = YDNSClient(
        username="your_username",
        password="your_password"
    )
    
    # Update with a specific IP
    success = client.update_host("yourhost.ydns.io", ip="192.168.1.100")
    
    if success:
        print("Update successful!\n")
    else:
        print("Update failed!\n")


def example_get_current_ip():
    """Example: Get current public IP address."""
    print("Example 3: Get current public IP")
    print("-" * 40)
    
    client = YDNSClient(
        username="your_username",
        password="your_password"
    )
    
    # Get current IP
    current_ip = client.get_current_ip()
    
    if current_ip:
        print(f"Your current public IP is: {current_ip}\n")
    else:
        print("Could not retrieve IP address\n")


def example_multiple_hosts():
    """Example: Update multiple hosts."""
    print("Example 4: Update multiple hosts")
    print("-" * 40)
    
    client = YDNSClient(
        username="your_username",
        password="your_password"
    )
    
    hosts = [
        "host1.ydns.io",
        "host2.ydns.io",
        "host3.ydns.io"
    ]
    
    success_count = 0
    for host in hosts:
        print(f"Updating {host}...")
        if client.update_host(host):
            success_count += 1
    
    print(f"\nSuccessfully updated {success_count}/{len(hosts)} hosts\n")


if __name__ == "__main__":
    print("YDNS Client - Usage Examples")
    print("=" * 40)
    print()
    print("Note: These examples will not work without valid credentials")
    print("Replace 'your_username' and 'your_password' with actual values")
    print()
    
    # Uncomment the examples you want to run:
    # example_basic_update()
    # example_specific_ip()
    # example_get_current_ip()
    # example_multiple_hosts()
    
    print("Edit this file to uncomment and run examples.")
