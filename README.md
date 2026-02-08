# 👻 GhostMAC

GhostMAC is a Python-based Linux networking tool that automatically scans your local network, extracts active device MAC addresses, and randomly switches your WiFi adapter's MAC address to one of the discovered devices.

This project is designed for educational purposes and helps demonstrate Linux networking, automation with Python, and basic red-team concepts used in cybersecurity.

---

## 🚀 Features

- 📡 Automatically detects local IP and subnet
- 🔍 Scans the network using `netdiscover`
- 🧾 Extracts MAC addresses of active devices
- 🎲 Randomly selects a MAC from discovered hosts
- 🔁 Changes your WiFi adapter MAC address
- ⚙️ Fully automated workflow
- 🐧 Built for Linux environments

---

## 🧠 Use Cases

- Learning MAC spoofing concepts
- Practicing Linux networking
- Cybersecurity lab experiments
- Red team learning and demonstrations
- Understanding subnet scanning

---

## 🛠️ Tech Stack

- Python 3
- subprocess
- re (Regular Expressions)
- Linux networking tools:
  - ifconfig
  - netdiscover
  - macchanger

---

## 📦 Requirements

Make sure the following packages are installed on your system:

```bash
sudo apt update
sudo apt install net-tools netdiscover macchanger
