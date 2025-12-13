# BLE Device Alert System
**A Bluetooth Low Energy (BLE) security demonstration project using Raspberry Pi 5 and Flipper Zero**

> *CNIT 176 Project - Winner Rasendriya*

---

## 🎯 Project Overview

This project implements a **BLE Sentry** - a security monitoring system that scans for Bluetooth Low Energy devices and alerts when unknown devices are detected. More importantly, it **demonstrates critical security vulnerabilities** in MAC address-based authentication by weaponizing the system with a Flipper Zero to execute multiple real-world attacks.

**One-Line Summary:**
*Billions of devices trust MAC addresses for security, and I'm going to show you why that's a mistake.*

---

## 🚨 Why This Matters

This project exposes a fundamental security flaw affecting **billions of devices worldwide**: using MAC addresses as authentication or trust indicators. Many corporate networks, IoT devices, and security systems rely on MAC whitelisting for access control—but as this project demonstrates:

- ✅ **MAC addresses are trivially spoofed** (anyone can impersonate a trusted device)
- ✅ **BLE devices broadcast their identity publicly** (passive surveillance is easy)
- ✅ **Systems can be overwhelmed** with fake device spam (denial of service)
- ✅ **No authentication exists at the physical layer** (anyone in range can attack)

**Impact:** An attacker within BLE range (30-100+ feet) can bypass security, cause chaos, or conduct mass surveillance, using consumer hardware costing less than $200.

---

## 🛠️ What Was Built

### **BLE Sentry Components:**

1. **BLE Scanner (`ble_scan.py`)** - Simple 10-second scanner to discover nearby BLE devices
2. **BLE Monitor (`ble_monitor.py`)** - Continuous monitoring with real-time device detection
3. **BLE Sentry (`ble_sentry.py`)** - Full security system with whitelist-based alerting
4. **Whitelist System (`whitelist.txt`)** - Trusted device MAC addresses

### **Security Architecture:**
- **Language:** Python 3.11.2
- **Library:** `bleak` (Bluetooth Low Energy library for Python)
- **Bluetooth Stack:** BlueZ 5.66 (Linux)
- **Platform:** Raspberry Pi OS (Debian-based)

---

## 🔥 Demonstrated Security Exploits

### **✅ Exploit 1: BLE Advertisement Spam (DoS)**
**Attack:** Flipper Zero broadcasts thousands of randomized fake BLE advertisements per second
**Result:** Sentry console flooded with false alerts → impossible to detect real threats (alert fatigue DoS)
**Tool Used:** Flipper Zero with Unleashed firmware - BLE Spam app

### **✅ Exploit 2: MAC Address Spoofing (Authentication Bypass)**
**Attack:** Added Flipper's MAC address to the whitelist
**Result:** Flipper becomes "trusted" and bypasses all security checks
**Proof:** Demonstrates that MAC addresses cannot be used as secure authentication

### **✅ Exploit 3: MAC Address Randomization**
**Discovery:** Modern devices (iPhone, iPad, laptops) randomize their MAC addresses for privacy
**Result:** Whitelisted devices disappear and reappear with new MACs → unreliable authentication
**Impact:** Shows the system can't reliably track even legitimate devices

### **✅ Exploit 4: Surveillance/Privacy Violation**
**Realization:** The BLE Sentry itself is a surveillance tool
**Capability:** Passively logs MAC addresses (PII) and tracks presence/proximity without consent
**Risk:** Can be weaponized to monitor individuals' movements

### **✅ Exploit 5: Whitelist Poisoning (Social Engineering)**
**Attack:** Convince administrator to add attacker's MAC to whitelist
**Result:** Attacker gains permanent trusted status
**Lesson:** Human trust is often the weakest link

---

## 📦 Hardware Requirements

- **Raspberry Pi 5** (or Pi 4 with Bluetooth)
- **Flipper Zero** with Unleashed custom firmware
- **External monitor** (HDMI)
- **Wireless keyboard & mouse** (Bluetooth or USB)
- **Laptop** (for Flipper firmware installation)
- **Power supply** for Raspberry Pi

---

## 💻 Software Requirements

### **Raspberry Pi:**
- Raspberry Pi OS (Debian-based Linux)
- Python 3.11+
- BlueZ Bluetooth stack (5.66+)
- `bleak` library

### **Flipper Zero:**
- Unleashed custom firmware (for BLE Spam capability)

### **Laptop (for Flipper firmware):**
- qFlipper desktop application
- Or web browser (Chrome/Edge) for web-based updater

---

## 🚀 Installation & Setup

### **1. Raspberry Pi Setup**

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python dependencies
sudo apt install python3-bleak -y

# Verify Bluetooth is working
hciconfig
# Should show hci0: UP RUNNING

# Check Python version
python3 --version
# Should be 3.11+
```

### **2. Clone This Repository**

```bash
cd ~
git clone https://github.com/yourusername/bledevicealert.git
cd bledevicealert
```

### **3. Create Whitelist**

```bash
nano whitelist.txt
```
Add trusted device MAC addresses (one per line):
```bash
# Trusted Devices
AA:BB:CC:DD:EE:FF
11:22:33:44:55:66
```

### **4. Install Unleashed Firmware on Flipper Zero**
- Connect Flipper to laptop via USB
- Download qFlipper: https://flipperzero.one/update
- Open qFlipper → Install from file
- Download Unleashed firmware: https://github.com/DarkFlippers/unleashed-firmware/releases/latest
- Install the `.tgz` file


