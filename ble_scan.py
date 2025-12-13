import asyncio
from bleak import BleakScanner

async def scan_devices():
	print("Scanning for BLE Devices for 10 seconds...")
	print("Make sure your personal devices, such as phone, laptop and iPad have Bluetooth turned ON\n")

	devices = await BleakScanner.discover(timeout=10.0)

	print(f"\nFound {len(devices)} devices:\n")
	print("-" * 70)

	for device in devices:
		name = device.name if device.name else "(Unknown)"
		mac = device.address
		rssi = device.rssi if hasattr(device, 'rssi') else "N/A"

		print(f"Name: {name}")
		print(f"MAC: {mac}")
		print(f"RSSI: {rssi} dBm")
		print("-" * 70)

asyncio.run(scan_devices())
