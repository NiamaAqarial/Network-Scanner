# Enhanced Nmap Automation Tool

## Overview
The Enhanced Nmap Automation Tool is a Python-based network scanner that automates port scanning using the `python-nmap` library. It supports multiple IP addresses, various scan types, and provides formatted output with port descriptions. Results are saved to JSON files for later analysis. This tool is designed for network administrators and security professionals to efficiently scan networks.

## Features
- **Multiple IP Scanning**: Scan one or more IP addresses in a single run (comma-separated).
- **Scan Types**:
  - SYN ACK Scan: Fast TCP scan for ports 1–1024.
  - UDP Scan: Scans UDP ports 1–1024.
  - Comprehensive Scan: Detailed TCP and UDP scan with scripts and OS detection.
  - Quick Scan: Scans common ports (22, 80, 443, 21, 23, 25, 53, 3389).
- **IP Validation**: Ensures only valid IPv4 addresses are scanned.
- **Port Descriptions**: Displays common service names for open ports (e.g., "Port 80: open (HTTP - Web Server)").
- **Result Saving**: Saves scan results to timestamped JSON files.
- **Error Handling**: Robust handling of invalid inputs, nmap errors, and user interruptions.
- **Formatted Output**: Clean, readable console output with visual separators.

## Prerequisites
- **Python 3.x**: Ensure Python 3 is installed.
- **nmap**: Install the nmap tool:
  - On Debian/Ubuntu: `sudo apt-get install nmap`
  - On Red Hat/CentOS: `sudo yum install nmap`
  - On macOS: `brew install nmap`
- **python-nmap**: Install the Python library: `pip install python-nmap`

## Installation
1. Clone or download this repository:
   ```bash
   git clone https://github.com/NiamaAqarial/Network-Scanner.git
   cd Network-Scanner
   ```
2. Install the required Python library:
   ```bash
   pip install python-nmap
   ```
3. Ensure `nmap` is installed on your system (see Prerequisites).

## Usage
1. Run the script:
   ```bash
   python3 network_scanner.py
   ```
2. Follow the prompts:
   - Enter one or more IP addresses (comma-separated, e.g., `192.168.1.1,192.168.1.2`).
   - Select a scan type (1–4):
     - 1: SYN ACK Scan
     - 2: UDP Scan
     - 3: Comprehensive Scan
     - 4: Quick Scan
3. View results in the console and find saved JSON files in the working directory (e.g., `scan_results_192.168.1.1_20250803_220125.json`).

### Example
```bash
$ python3 network_scanner.py
Welcome to Enhanced Nmap Automation Tool
<---------------------------------------->
Enter IP address(es) to scan (comma-separated for multiple): 192.168.1.1

Scanning IP: 192.168.1.1
Available scan types:
1) SYN ACK Scan (TCP, fast)
2) UDP Scan
3) Comprehensive Scan (TCP+UDP, detailed)
4) Quick Scan (common ports)

Select scan type (1-4): 1

Scan Results for 192.168.1.1:
--------------------------------------------------
IP Status: up
Nmap Version: (7, 94)
Scan Info: {'tcp': {'method': 'syn', 'services': '1-1024'}}

Open TCP Ports:
------------------------------
Port 80: open (HTTP - Web Server)
Port 443: open (HTTPS - Secure Web Server)

Results saved to scan_results_192.168.1.1_20250803_220125.json
==================================================
```

## Important Notes
- **Permissions**: Network scanning requires appropriate permissions. Only scan networks you own or have explicit authorization to scan. Unauthorized scanning may violate laws or network policies.
- **Port Range**: Most scans cover ports 1–1024, except the Quick Scan, which targets common ports. Modify the `scanner.scan` calls in the code to change port ranges.
- **Error Handling**: The tool handles invalid IPs, missing nmap installations, and scan errors gracefully. Check console output for error messages.
- **Dependencies**: Ensure `nmap` and `python-nmap` are installed, or the script will exit with an error.

## File Structure
- `network_scanner.py`: The main Python script for the scanner.
- `scan_results_*.json`: Output files containing scan results (generated per IP and timestamp).

## Contributing
Contributions are welcome! Please submit issues or pull requests to the repository. Suggested improvements:
- Support for CIDR notation (e.g., `192.168.1.0/24`).
- Custom port range input.
- Additional scan types or service detection.

## License
This project is licensed under the MIT License. See the `LICENSE` file for details.

## Disclaimer
This tool is for educational and authorized use only. The author is not responsible for misuse or any legal consequences resulting from unauthorized scanning.