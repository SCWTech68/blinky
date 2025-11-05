#!/usr/bin/env python3
"""
Simple Flash Example
====================

This is the simplest way to use the NVMe LED Flasher.
Perfect for beginners!

What this does:
- Creates a flasher for a specific NVMe device
- Flashes the LED using the identification pattern
- Runs for 30 seconds so you can see which drive it is
"""

# Import the NVMELedFlasher class from our module
# Make sure nvme_led_flasher.py is in the same directory or Python path
from nvme_led_flasher import NVMELedFlasher

# Step 1: Create a flasher object for your NVMe device
# Replace 'nvme0' with your device name (nvme0, nvme1, nvme2, etc.)
device_name = 'nvme0'
flasher = NVMELedFlasher(device_name)

# Step 2: Flash the LED with the identification pattern
# This will flash for 30 seconds with a distinctive 3-flash pattern
print(f"Starting to flash {device_name}...")
print("Watch for the flashing LED on your drive!")

# Run the identification pattern
success = flasher.identify_for_removal(duration=30)

# Step 3: Check if it worked
if success:
    print("\nSuccess! The drive was flashed.")
    print("You should have seen the LED blinking.")
else:
    print("\nFailed to flash the drive.")
    print("The drive may not support LED control.")
