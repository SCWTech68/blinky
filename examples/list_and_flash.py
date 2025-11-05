#!/usr/bin/env python3
"""
List and Flash Example
======================

This example shows how to:
1. List all available NVMe devices
2. Let the user choose one
3. Flash the selected device

This is useful when you don't know what devices are available.
"""

# Import the NVMELedFlasher class
from nvme_led_flasher import NVMELedFlasher

# Step 1: Create a flasher instance (no device specified yet)
flasher = NVMELedFlasher()

# Step 2: Get a list of all NVMe devices on the system
print("Searching for NVMe devices...")
devices = flasher.list_available_devices()

# Step 3: Check if any devices were found
if not devices:
    print("No NVMe devices found on this system.")
    print("Make sure you have NVMe SSDs installed.")
    exit(1)

# Step 4: Display the available devices
print(f"\nFound {len(devices)} NVMe device(s):")
for i, device in enumerate(devices, 1):
    print(f"  {i}. {device}")

# Step 5: Ask the user to choose a device
print("\nWhich device would you like to flash?")
choice = input(f"Enter device name (e.g., {devices[0]}): ").strip()

# Step 6: Validate the choice
if choice not in devices:
    print(f"Error: '{choice}' is not in the list of available devices.")
    exit(1)

# Step 7: Set up the flasher for the chosen device
flasher.device_name = choice
flasher._find_led_path()

# Step 8: Flash the selected device
print(f"\nFlashing {choice}...")
print("Watch your drives to see which one is blinking!")
print("(The pattern is: 3 quick flashes, pause, repeat)")
print()

# Run for 30 seconds
flasher.identify_for_removal(duration=30)

print(f"\nDone! {choice} should have been flashing.")
