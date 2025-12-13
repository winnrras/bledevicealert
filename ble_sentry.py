import asyncio
from bleak import BleakScanner
from datetime import datetime

# Load whitelist from file
def load_whitelist(filename="whitelist.txt"):
	"""Load MAC addresses from whitelist file"""
	try:
		with open(filename, 'r') as f:
			# Read lines, strip whitespace, ignore empty lines and comments
			macs = [line.strip().upper() for line in f
				if line.strip() and not line.startswith('#')]
			return set(macs)
	except FileNotFoundError:
		print(f"WARNING: {filename} not found! Creating empty whitelist.")
		return set()

# Dictionary to store seen devices (to avoid duplicate alerts)
seen_devices = {}
whitelist = load_whitelist()

def detection_callback(device, advertisement_data):
	"""Called whenever a BLE advertisement is detected"""
	mac = device.address.upper()
	name = device.name if device.name else "(Unknown)"
	rssi = advertisement_data.rssi

	# Only process if this is a new device we haven't seen before
	if mac not in seen_devices:
		seen_devices[mac] = {"name": name, "rssi": rssi}

		# Check if MAC is on whitelist
		if mac not in whitelist:
			# ALERT: Unknown Device
			timestamp = datetime.now().strftime("%H:%M:%S")
			print(f"\n{'='*70}")
			print(f"ALERT: UNKNOWN DEVICE DETECTED")
			print(f"{'='*70}")
			print(f"Time:	{timestamp}")
			print(f"Name:	{name}")
			print(f"MAC:	{mac}")
			print(f"RSSI:	{rssi} dBm")
			print(f"Status:	NOT ON WHITELIST")
			print(f"{'='*70}\n")
		else:
			# Trusted device - slient
			# timestamp = datetime.now().strftime("%H:%M:%S")
			# print(f"[{timestamp}], Trusted device: {name} ({mac}")
			pass

async def run_sentry():
	"""Run the BLE Sentry"""
	print("="*70)
	print("BLE SENTRY - UNKNOWN DEVICE ALERT SYSTEM")
	print("="*70)
	print(f"Whitelist loaded: {len(whitelist)} trusted MAC addresses")
	if whitelist:
		print("Trusted devices")
		for mac in whitelist:
			print(f"{mac} checked")
	else:
		print("Whitelist is empty - all devices will trigger alerts!")
	print("="*70)
	print("Monitoring for unknown BLE devices... Press Ctrl+C to stop")
	print("="*70)
	print()

	# Create scanner with callback
	scanner = BleakScanner(detection_callback=detection_callback)

	await scanner.start()

	try:
		# Run forever until Ctrl+C
		while True:
			await asyncio.sleep(1)
	except KeyboardInterrupt:
		print("\n\n" + "="*70)
		print("Stopping BLE Sentry...")
		await scanner.stop()
		print(f"Total devices detected: {len(seen_devices)}")
		print(f"Unknown devices: {len([m for m in seen_devices if m not in whitelist])}")
		print("="*70)
		print("Sentry shutdown successfully")

asyncio.run(run_sentry())
