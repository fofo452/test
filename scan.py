import subprocess
import sys

def run_nmap(target, scan_type):
    # Mapping user choices to Nmap commands
    commands = {
        "1": ["nmap", "-T4", "-F", target],           # Fast Scan
        "2": ["nmap", "-sV", target],                 # Service Version Detection
        "3": ["nmap", "-O", target],                  # OS Detection
        "4": ["nmap", "-sS", "-T4", "-A", "-v", target] # Aggressive Scan
    }
    
    if scan_type in commands:
        print(f"\n[*] Running scan on target: {target}...")
        try:
            # Execute the command and capture output
            result = subprocess.run(commands[scan_type], capture_output=True, text=True)
            print("\n--- Scan Results ---")
            print(result.stdout)
        except Exception as e:
            print(f"[!] An error occurred while executing nmap: {e}")
    else:
        print("[!] Invalid option selected.")

def main():
    print("=== Nmap Automation Tool ===")
    target = input("Enter the target IP address or range: ")
    
    print("\nSelect the type of scan:")
    print("1. Fast Scan")
    print("2. Service Version Detection")
    print("3. OS Detection")
    print("4. Aggressive Scan")
    
    choice = input("\nEnter option number (1-4): ")
    
    run_nmap(target, choice)

if __name__ == "__main__":
    main()