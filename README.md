# YDNS Dynamic DNS Client

A simple Python client for updating DNS records via the [YDNS](https://ydns.io) Dynamic DNS service.

## Features

- Update YDNS DNS records automatically
- Get current public IP address
- Support for configuration files and command-line arguments
- Simple and lightweight implementation

## Installation

1. Clone this repository:
```bash
git clone https://github.com/diebartdies/drcarlo.git
cd drcarlo
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Make the script executable (optional):
```bash
chmod +x ydns_client.py
```

## Configuration

### Option 1: Configuration File

Create a `config.ini` file based on the example:

```bash
cp config.ini.example config.ini
```

Edit `config.ini` with your YDNS credentials:

```ini
[ydns]
username = your_username_here
password = your_password_here
host = yourhost.ydns.io
```

### Option 2: Command-Line Arguments

You can provide all parameters directly via command line (see Usage below).

## Usage

### Update DNS Record

Using config file:
```bash
python ydns_client.py
```

Using command-line arguments:
```bash
python ydns_client.py -u username -p password -H yourhost.ydns.io
```

Update with a specific IP address:
```bash
python ydns_client.py -u username -p password -H yourhost.ydns.io -i 192.168.1.100
```

### Get Current Public IP

```bash
python ydns_client.py --get-ip -u username -p password
```

### Command-Line Options

```
-u, --username    YDNS API username
-p, --password    YDNS API password
-H, --host        Hostname to update (e.g., myhost.ydns.io)
-i, --ip          IP address to set (optional, uses current public IP if not specified)
-c, --config      Configuration file path (default: config.ini)
--get-ip          Display current public IP and exit
```

## Automating Updates

### Linux/macOS (cron)

Add to your crontab to run every 5 minutes:

```bash
*/5 * * * * /usr/bin/python3 /path/to/ydns_client.py
```

### Windows (Task Scheduler)

Create a scheduled task to run `python ydns_client.py` at your desired interval.

## Programmatic Usage

You can also use the YDNS client as a library in your own Python scripts. See `examples.py` for usage examples:

```python
from ydns_client import YDNSClient

client = YDNSClient(username="your_username", password="your_password")
client.update_host("yourhost.ydns.io")
```

## Testing

Run the included tests to verify the client:

```bash
python3 test_ydns.py
```

## YDNS API

This client uses the YDNS API v1:
- API Documentation: https://ydns.io/api/v1/
- Update endpoint: `https://ydns.io/api/v1/update`
- IP lookup endpoint: `https://ydns.io/api/v1/ip`

## Requirements

- Python 3.6+
- requests library

## License

This project is licensed under the GNU General Public License v2.0 - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## About YDNS

YDNS is a free Dynamic DNS service that allows you to maintain up-to-date DNS records even when your IP address changes frequently. Perfect for home servers, IP cameras, and other devices with dynamic IP addresses.

For more information, visit [ydns.io](https://ydns.io).
