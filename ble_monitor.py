import asyncio
from bleak import BleakScanner
from datetime import datetime

seen_devices = {}

def detection_callback(device, advertisement_data):
	"""Called whenever a BLE advertisement is detected"""
	mac = device.address
	name = device.name if device.name else "(Unknown)"
	rssi = advertisement_data.rssi

	# Only print if this is a new device that has not been seen before
	if mac not in seen_devices:
		timestamp = datetime.now().strftime("%H:%M:%S")
		print(f"[{timestamp}] NEW DEVICE DETECTED!")
		print(f"  Name: {name}")
		print(f"  MAC: {mac}")
		print(f"  RSSI: {rssi} dBm")
		print("-" * 60)

		# Mark this device as seen
		seen_devices[mac] = {"name": name, "rssi": rssi}

async def monitor_ble():
	"""COntinuously monitor for BLE devices"""
	print("=" * 60)
	print("BLE PRIVACY AUDITOR - Continuous Monitoring")
	print("=" * 60)
	print("Scanning for BLE devices... Press Ctrl+C to stop")
	print("=" * 60)
	print()

	# Create scanner with callback
	scanner = BleakScanner(detection_callback=detection_callback)

	await scanner.start()

	try:
		# Run forever until Ctrl+C pressed
		while True:
			await asyncio.sleep(1)
	except KeyboardInterrupt:
		print("\n\nStopping scanner...")
		await scanner.stop()
		print(f"\nTotal devices detected: {len(seen_devices)}")
		print("Scan complete!")

asyncio.run(monitor_ble())

