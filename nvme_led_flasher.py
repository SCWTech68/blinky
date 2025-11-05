#!/usr/bin/env python3
"""
NVMe SSD LED Flasher Module
Version: 1.0.0
Author: Blinky Project
Description: This module provides functions to flash/blink the LED light on NVMe SSDs
             to help identify drives for safe removal.
"""

import os
import sys
import time
import glob
from pathlib import Path


class NVMELedFlasher:
    """
    A class to control LED lights on NVMe SSD drives.

    This class helps you identify which physical drive you want to remove
    by flashing its LED light in a visible pattern.
    """

    def __init__(self, device_name=None):
        """
        Initialize the NVMe LED flasher.

        Args:
            device_name (str, optional): The NVMe device name (e.g., 'nvme0', 'nvme1').
                                        If None, you'll need to specify it later.

        Example:
            flasher = NVMELedFlasher('nvme0')
        """
        self.device_name = device_name
        self.led_path = None

        # If a device name was provided, try to find its LED control path
        if device_name:
            self._find_led_path()

    def _find_led_path(self):
        """
        Internal method to locate the LED control file in the system.

        On Linux systems, LED controls are typically found in:
        /sys/class/leds/

        This method searches for the LED associated with the specified NVMe device.
        """
        # Common LED paths for NVMe drives
        # Pattern 1: /sys/class/leds/<device>:<color>:<function>/brightness
        led_patterns = [
            f"/sys/class/leds/*{self.device_name}*",
            f"/sys/class/block/{self.device_name}/device/led",
            f"/sys/class/nvme/{self.device_name}/led",
        ]

        # Search through all possible LED paths
        for pattern in led_patterns:
            matches = glob.glob(pattern)
            if matches:
                # Use the first match found
                self.led_path = matches[0]
                # If it's a directory, look for the brightness file inside
                if os.path.isdir(self.led_path):
                    brightness_file = os.path.join(self.led_path, "brightness")
                    if os.path.exists(brightness_file):
                        self.led_path = brightness_file
                return

        # If no LED path found, set to None
        self.led_path = None

    def list_available_devices(self):
        """
        List all NVMe devices available on the system.

        Returns:
            list: A list of NVMe device names (e.g., ['nvme0', 'nvme1'])

        Example:
            flasher = NVMELedFlasher()
            devices = flasher.list_available_devices()
            print(f"Available NVMe devices: {devices}")
        """
        # Look for NVMe devices in /dev/
        nvme_devices = []

        # Find all nvme* devices (nvme0, nvme1, etc.)
        device_pattern = "/dev/nvme*n1"  # n1 is the namespace
        devices = glob.glob(device_pattern)

        # Extract just the device name (e.g., 'nvme0' from '/dev/nvme0n1')
        for device in devices:
            # Get the base name and remove 'n1' suffix
            base_name = os.path.basename(device).replace('n1', '')
            nvme_devices.append(base_name)

        return sorted(nvme_devices)

    def set_led_state(self, state):
        """
        Set the LED to ON or OFF.

        Args:
            state (str or int): 'on', 'off', 1, or 0
                               'on' or 1 = LED turns ON
                               'off' or 0 = LED turns OFF

        Returns:
            bool: True if successful, False if failed

        Example:
            flasher = NVMELedFlasher('nvme0')
            flasher.set_led_state('on')   # Turn LED on
            time.sleep(2)
            flasher.set_led_state('off')  # Turn LED off
        """
        # Check if we have a valid LED path
        if not self.led_path:
            print(f"Error: LED path not found for device {self.device_name}")
            print("The device may not support LED control.")
            return False

        # Convert state to a number (1 for on, 0 for off)
        if state in ['on', 1, '1', True]:
            value = '1'
        elif state in ['off', 0, '0', False]:
            value = '0'
        else:
            print(f"Error: Invalid state '{state}'. Use 'on', 'off', 1, or 0.")
            return False

        # Try to write the value to the LED control file
        try:
            with open(self.led_path, 'w') as led_file:
                led_file.write(value)
            return True
        except PermissionError:
            print("Error: Permission denied. You may need to run this script with sudo.")
            return False
        except Exception as e:
            print(f"Error setting LED state: {e}")
            return False

    def flash_pattern(self, on_time=0.5, off_time=0.5, repeat=5):
        """
        Flash the LED in a pattern to identify the drive.

        Args:
            on_time (float): How long the LED stays ON (in seconds). Default: 0.5
            off_time (float): How long the LED stays OFF (in seconds). Default: 0.5
            repeat (int): How many times to repeat the flash pattern. Default: 5

        Returns:
            bool: True if successful, False if failed

        Example:
            flasher = NVMELedFlasher('nvme0')
            # Flash 10 times, 1 second on, 1 second off
            flasher.flash_pattern(on_time=1.0, off_time=1.0, repeat=10)
        """
        print(f"Flashing LED for device {self.device_name}")
        print(f"Pattern: {repeat} flashes, {on_time}s ON, {off_time}s OFF")

        # Repeat the flash pattern the specified number of times
        for i in range(repeat):
            # Turn LED ON
            if not self.set_led_state('on'):
                return False

            # Wait while LED is ON
            time.sleep(on_time)

            # Turn LED OFF
            if not self.set_led_state('off'):
                return False

            # Wait while LED is OFF (except on the last iteration)
            if i < repeat - 1:
                time.sleep(off_time)

        print("Flash pattern completed!")
        return True

    def rapid_flash(self, duration=10):
        """
        Rapidly flash the LED for a specified duration.
        Useful for quick identification of the drive.

        Args:
            duration (float): How long to flash in seconds. Default: 10

        Returns:
            bool: True if successful, False if failed

        Example:
            flasher = NVMELedFlasher('nvme0')
            flasher.rapid_flash(duration=5)  # Flash rapidly for 5 seconds
        """
        print(f"Rapid flashing LED for {duration} seconds on device {self.device_name}")

        # Calculate how many flashes we can fit in the duration
        # Using 0.2 seconds per cycle (0.1 on, 0.1 off)
        cycle_time = 0.2
        num_flashes = int(duration / cycle_time)

        # Execute the rapid flash pattern
        return self.flash_pattern(on_time=0.1, off_time=0.1, repeat=num_flashes)

    def pulse_pattern(self, duration=10, pulse_speed=1.0):
        """
        Create a pulsing effect (slow blink) for drive identification.

        Args:
            duration (float): Total duration in seconds. Default: 10
            pulse_speed (float): Speed multiplier (higher = faster). Default: 1.0

        Returns:
            bool: True if successful, False if failed

        Example:
            flasher = NVMELedFlasher('nvme0')
            flasher.pulse_pattern(duration=15, pulse_speed=1.5)
        """
        print(f"Pulsing LED for {duration} seconds on device {self.device_name}")

        # Calculate pulse timing
        base_on_time = 1.5 / pulse_speed
        base_off_time = 1.5 / pulse_speed
        num_pulses = int(duration / (base_on_time + base_off_time))

        # Execute the pulse pattern
        return self.flash_pattern(on_time=base_on_time, off_time=base_off_time, repeat=num_pulses)

    def identify_for_removal(self, duration=30):
        """
        Run an identification pattern suitable for drive removal.
        This uses a distinctive pattern that's easy to spot.

        Args:
            duration (float): How long to run the identification pattern. Default: 30 seconds

        Returns:
            bool: True if successful, False if failed

        Example:
            # This is the recommended method for identifying drives for removal
            flasher = NVMELedFlasher('nvme0')
            flasher.identify_for_removal(duration=30)
            # Now you can safely remove the drive that's flashing
        """
        print("=" * 60)
        print(f"IDENTIFYING DRIVE FOR SAFE REMOVAL: {self.device_name}")
        print("=" * 60)
        print(f"The LED will flash for {duration} seconds.")
        print("Watch for the flashing drive, then you can safely remove it.")
        print("=" * 60)

        # Use a distinctive pattern: 3 quick flashes, then a pause
        # Repeat this pattern for the specified duration
        end_time = time.time() + duration

        while time.time() < end_time:
            # Three quick flashes
            for _ in range(3):
                if not self.set_led_state('on'):
                    return False
                time.sleep(0.2)
                if not self.set_led_state('off'):
                    return False
                time.sleep(0.2)

            # Longer pause between sequences
            time.sleep(1.0)

        # Turn off the LED when done
        self.set_led_state('off')
        print("\nIdentification complete. You may now safely remove the drive.")
        return True


def main():
    """
    Main function - runs when this script is executed directly.
    Provides a command-line interface for the LED flasher.
    """
    print("=" * 60)
    print("NVMe SSD LED Flasher - Version 1.0.0")
    print("=" * 60)

    # Create a flasher instance without a specific device
    flasher = NVMELedFlasher()

    # List available NVMe devices
    devices = flasher.list_available_devices()

    if not devices:
        print("\nNo NVMe devices found on this system.")
        print("Make sure you have NVMe SSDs installed.")
        sys.exit(1)

    print(f"\nAvailable NVMe devices: {', '.join(devices)}")

    # If running with command-line arguments
    if len(sys.argv) > 1:
        device_name = sys.argv[1]
    else:
        # Ask user to select a device
        print("\nWhich device would you like to flash?")
        device_name = input(f"Enter device name (e.g., {devices[0]}): ").strip()

    # Create flasher for the selected device
    flasher = NVMELedFlasher(device_name)

    # Run the identification pattern
    print(f"\nStarting identification pattern for {device_name}...")
    print("Press Ctrl+C to stop early.\n")

    try:
        # Flash for 30 seconds by default
        flasher.identify_for_removal(duration=30)
    except KeyboardInterrupt:
        print("\n\nFlashing stopped by user.")
        flasher.set_led_state('off')
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)


# This block runs only when the script is executed directly
# (not when imported as a module into other code)
if __name__ == "__main__":
    main()
