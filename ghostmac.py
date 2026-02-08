import subprocess
import re
import random 

def get_local_ip():
    command = ["ifconfig", "wlo1"]
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        output = result.stdout
        print(f"The output is:\n{output}")
    except subprocess.CalledProcessError as e:
        print(f"Command failed with error code {e.returncode}")
        print(f"Error output:\n{e.stderr}")
        return None
    except FileNotFoundError:
        print(f"Error: The command '{command[0]}' was not found.")
        return None

    pattern = re.compile(
        r'inet\s+((?:25[0-5]|2[0-4]\d|1?\d{1,2})\.(?:25[0-5]|2[0-4]\d|1?\d{1,2})\.(?:25[0-5]|2[0-4]\d|1?\d{1,2})\.(?:25[0-5]|2[0-4]\d|1?\d{1,2}))'
    )
    ip_match = pattern.search(output)
    if ip_match:
        ip_address = ip_match.group(1).strip()
        print("Found IP:", ip_address)
        return ip_address + "/24"
    else:
        print("Error: No IP found")
        return None


def mac_searcher(subnet):
    if not subnet:
        return None
    try:
        cmd = ['sudo', 'netdiscover', '-r', subnet, '-P']
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return result.stdout
    except subprocess.TimeoutExpired:
        print("Scan timed out. Network may be too large or no devices found.")
        return None
    except Exception as e:
        print(f"Error running netdiscover: {e}")
        print("Make sure you run this script with sudo privileges!")
        return None


def mac_parser(output):
    macs = []
    if not output:
        return macs

    mac_pattern = re.compile(r'([0-9A-Fa-f]{2}[:\-]){5}([0-9A-Fa-f]{2})')
    for line in output.splitlines():
        match = mac_pattern.search(line)
        if match:
            macs.append(match.group())
    return macs
def mac_changer(macs):
    random_mac=random.choice(macs)
    try:
        subprocess.run(["sudo", "ifconfig", "wlo1", "down"], check=True)
        subprocess.run(["sudo", "macchanger", "-m", random_mac, "wlo1"], check=True)
        subprocess.run(["sudo", "ifconfig", "wlo1", "up"], check=True)
        print(f" MAC address for wlo1 successfully changed to {random_mac}")
    except subprocess.CalledProcessError as e:
        print(f" Failed to change MAC address: {e}")
    except Exception as e:
        print(f"Error: {e}")





if __name__ == "__main__":Dev
    subnet = get_local_ip()
    scan_output = mac_searcher(subnet)
    mac_list = mac_parser(scan_output)
    print("MAC addresses found:", mac_list)

    # Change MAC to a random one from the list
    mac_changer(mac_list)
