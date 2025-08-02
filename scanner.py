#!/usr/bin/python3

import nmap
import json
from datetime import datetime
import sys
import re

def validate_ip(ip):
    """Validate IP address format."""
    ip_pattern = r'^(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$'
    return bool(re.match(ip_pattern, ip))

def get_port_description(port):
    """Return a description of common ports."""
    common_ports = {
        22: "SSH - Secure Shell",
        80: "HTTP - Web Server",
        443: "HTTPS - Secure Web Server",
        21: "FTP - File Transfer Protocol",
        23: "Telnet",
        25: "SMTP - Mail Server",
        53: "DNS - Domain Name System",
        3389: "RDP - Remote Desktop Protocol"
    }
    return common_ports.get(port, "Unknown service")

def save_results(ip, results):
    """Save scan results to a JSON file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"scan_results_{ip}_{timestamp}.json"
    with open(filename, 'w') as f:
        json.dump(results, f, indent=4)
    print(f"\nResults saved to {filename}")

def print_scan_results(scanner, ip):
    """Print formatted scan results."""
    print(f"\nScan Results for {ip}:")
    print("-" * 50)
    print(f"IP Status: {scanner[ip].state()}")
    print(f"Nmap Version: {scanner.nmap_version()}")
    print(f"Scan Info: {scanner.scaninfo()}")
    
    if 'tcp' in scanner[ip].all_protocols():
        print("\nOpen TCP Ports:")
        print("-" * 30)
        for port in scanner[ip]['tcp'].keys():
            state = scanner[ip]['tcp'][port]['state']
            service = get_port_description(port)
            print(f"Port {port}: {state} ({service})")

def main():
    print("Welcome to Enhanced Nmap Automation Tool")
    print("<" + "-" * 40 + ">")
    
    try:
        scanner = nmap.PortScanner()
    except nmap.PortScannerError:
        print("Error: Nmap not found. Please install nmap and python-nmap.")
        sys.exit(1)
    
    # Get IP input and validate
    ip_input = input("Enter IP address(es) to scan (comma-separated for multiple): ")
    ip_list = [ip.strip() for ip in ip_input.split(',')]
    
    for ip in ip_list:
        if not validate_ip(ip):
            print(f"Invalid IP address: {ip}")
            continue
            
        print(f"\nScanning IP: {ip}")
        
        # Scan type selection
        print("\nAvailable scan types:")
        print("1) SYN ACK Scan (TCP, fast)")
        print("2) UDP Scan")
        print("3) Comprehensive Scan (TCP+UDP, detailed)")
        print("4) Quick Scan (common ports)")
        
        resp = input("\nSelect scan type (1-4): ")
        
        try:
            scan_results = {}
            if resp == '1':
                scanner.scan(ip, '1-1024', '-v -sS')
                scan_results = scanner[ip]
            elif resp == '2':
                scanner.scan(ip, '1-1024', '-v -sU')
                scan_results = scanner[ip]
            elif resp == '3':
                scanner.scan(ip, '1-1024', '-v -sS -sU -sC -A')
                scan_results = scanner[ip]
            elif resp == '4':
                scanner.scan(ip, '22,80,443,21,23,25,53,3389', '-v -sS')
                scan_results = scanner[ip]
            else:
                print("Invalid scan type selected!")
                continue
                
            # Print and save results
            print_scan_results(scanner, ip)
            save_results(ip, scanner[ip])
            
        except nmap.PortScannerError as e:
            print(f"Scan error for {ip}: {str(e)}")
        except Exception as e:
            print(f"Unexpected error for {ip}: {str(e)}")
            
        print("\n" + "=" * 50)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nScan interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"Fatal error: {str(e)}")
        sys.exit(1)