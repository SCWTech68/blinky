#!/usr/bin/env python3
"""
Integration Example
===================

This example shows how to integrate the LED flasher into your existing code.

Imagine you have a disk management system and you want to add a feature
that lets users identify drives before removal. This shows how to do it!
"""

# Import the NVMELedFlasher class
from nvme_led_flasher import NVMELedFlasher
import sys


# ============================================================================
# YOUR EXISTING CODE MIGHT LOOK LIKE THIS:
# ============================================================================

class DiskManager:
    """
    This represents your existing disk management code.
    We'll add LED flashing functionality to it!
    """

    def __init__(self):
        """Initialize the disk manager."""
        self.drives = []
        self._discover_drives()

    def _discover_drives(self):
        """
        Internal method to discover available drives.
        In real code, this might query the system for drive information.
        """
        # For this example, we'll use the NVMELedFlasher to list drives
        flasher = NVMELedFlasher()
        self.drives = flasher.list_available_devices()

    def list_drives(self):
        """
        List all available drives.
        This is your existing function that already exists in your code.
        """
        print("Available drives:")
        for drive in self.drives:
            print(f"  - {drive}")
        return self.drives

    # ========================================================================
    # NEW FUNCTION: Add this to your existing code!
    # ========================================================================

    def identify_drive(self, drive_name, duration=30):
        """
        Flash the LED on a drive to identify it physically.

        This is the NEW function you can add to your existing code!

        Args:
            drive_name (str): The drive to identify (e.g., 'nvme0')
            duration (int): How long to flash in seconds

        Returns:
            bool: True if successful, False if failed
        """
        # Validate the drive exists in our list
        if drive_name not in self.drives:
            print(f"Error: Drive {drive_name} not found")
            return False

        print(f"\n{'='*60}")
        print(f"IDENTIFYING DRIVE: {drive_name}")
        print(f"{'='*60}")

        # Create a flasher for this specific drive
        flasher = NVMELedFlasher(drive_name)

        # Flash the drive with the identification pattern
        success = flasher.identify_for_removal(duration=duration)

        if success:
            print(f"\n{drive_name} identification complete!")
            return True
        else:
            print(f"\nFailed to identify {drive_name}")
            print("The drive may not support LED control.")
            return False

    # ========================================================================
    # EXISTING FUNCTION: Your existing drive removal function
    # ========================================================================

    def prepare_for_removal(self, drive_name):
        """
        Prepare a drive for safe removal.
        This might be an existing function in your code.

        Now it can call identify_drive() first!
        """
        print(f"\nPreparing {drive_name} for removal...")

        # STEP 1: Flash the LED so user can identify it (NEW!)
        print("Step 1: Identifying the physical drive...")
        if not self.identify_drive(drive_name, duration=20):
            print("Warning: Could not flash LED, proceeding anyway...")

        # STEP 2: Your existing removal preparation code would go here
        print("Step 2: Unmounting filesystems...")
        # unmount_filesystem(drive_name)  # Your existing code

        print("Step 3: Flushing buffers...")
        # flush_buffers(drive_name)  # Your existing code

        print(f"\n{drive_name} is ready for safe removal!")
        return True


# ============================================================================
# EXAMPLE USAGE: How you'd use this in your application
# ============================================================================

def main():
    """
    Main function showing how to use the DiskManager with LED flashing.
    """
    print("Disk Management System - With LED Identification!")
    print("=" * 60)

    # Create a disk manager instance
    manager = DiskManager()

    # List all drives
    drives = manager.list_drives()

    if not drives:
        print("No drives found!")
        return

    # Example 1: Just identify a drive (flash the LED)
    print("\n--- Example 1: Just Identify a Drive ---")
    drive_to_identify = drives[0]
    manager.identify_drive(drive_to_identify, duration=10)

    # Example 2: Prepare a drive for removal (includes LED flashing)
    if len(sys.argv) > 1:
        print("\n--- Example 2: Prepare Drive for Removal ---")
        drive_to_remove = sys.argv[1]
        manager.prepare_for_removal(drive_to_remove)


# ============================================================================
# RUN THE EXAMPLE
# ============================================================================

if __name__ == "__main__":
    main()
