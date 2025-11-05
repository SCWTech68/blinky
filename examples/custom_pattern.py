#!/usr/bin/env python3
"""
Custom Pattern Example
======================

This example shows how to create your own custom flash patterns.

You can customize:
- How long the LED is ON
- How long the LED is OFF
- How many times to repeat
- Create your own unique patterns
"""

# Import required modules
from nvme_led_flasher import NVMELedFlasher
import time


def sos_pattern(flasher):
    """
    Flash an SOS pattern in Morse code!

    S = three short flashes (• • •)
    O = three long flashes (— — —)
    S = three short flashes (• • •)

    Args:
        flasher: An NVMELedFlasher instance
    """
    print("Flashing SOS pattern in Morse code!")

    # S: Three short flashes
    print("S (• • •)")
    flasher.flash_pattern(on_time=0.2, off_time=0.2, repeat=3)
    time.sleep(0.5)  # Pause between letters

    # O: Three long flashes
    print("O (— — —)")
    flasher.flash_pattern(on_time=0.6, off_time=0.2, repeat=3)
    time.sleep(0.5)  # Pause between letters

    # S: Three short flashes
    print("S (• • •)")
    flasher.flash_pattern(on_time=0.2, off_time=0.2, repeat=3)

    print("SOS pattern complete!")


def heartbeat_pattern(flasher, duration=10):
    """
    Create a heartbeat-like pattern: two quick flashes, then a pause.
    Like: flash-flash ... pause ... flash-flash ... pause

    Args:
        flasher: An NVMELedFlasher instance
        duration: How long to run the pattern (seconds)
    """
    print(f"Flashing heartbeat pattern for {duration} seconds")

    end_time = time.time() + duration

    while time.time() < end_time:
        # First beat
        flasher.set_led_state('on')
        time.sleep(0.2)
        flasher.set_led_state('off')
        time.sleep(0.2)

        # Second beat
        flasher.set_led_state('on')
        time.sleep(0.2)
        flasher.set_led_state('off')

        # Pause (like the pause between heartbeats)
        time.sleep(1.0)

    flasher.set_led_state('off')
    print("Heartbeat pattern complete!")


def wave_pattern(flasher, waves=5):
    """
    Create a wave pattern: gradually increasing and decreasing flash speed.

    Args:
        flasher: An NVMELedFlasher instance
        waves: Number of waves to create
    """
    print(f"Creating {waves} wave patterns")

    for wave in range(waves):
        print(f"Wave {wave + 1}/{waves}")

        # Speed up (flash gets faster)
        for speed in [0.5, 0.4, 0.3, 0.2, 0.1]:
            flasher.set_led_state('on')
            time.sleep(speed)
            flasher.set_led_state('off')
            time.sleep(speed)

        # Slow down (flash gets slower)
        for speed in [0.1, 0.2, 0.3, 0.4, 0.5]:
            flasher.set_led_state('on')
            time.sleep(speed)
            flasher.set_led_state('off')
            time.sleep(speed)

        time.sleep(0.5)  # Pause between waves

    flasher.set_led_state('off')
    print("Wave pattern complete!")


def main():
    """
    Main function to demonstrate custom patterns.
    """
    print("Custom Flash Pattern Examples")
    print("=" * 60)

    # Set up flasher for nvme0 (change this to your device)
    device = 'nvme0'
    flasher = NVMELedFlasher(device)

    print(f"\nUsing device: {device}")
    print("\nWe'll demonstrate three custom patterns:")
    print("1. SOS in Morse code")
    print("2. Heartbeat pattern")
    print("3. Wave pattern")
    print()

    # Pattern 1: SOS
    input("Press Enter to see the SOS pattern...")
    sos_pattern(flasher)
    print()

    # Pattern 2: Heartbeat
    input("Press Enter to see the heartbeat pattern...")
    heartbeat_pattern(flasher, duration=10)
    print()

    # Pattern 3: Wave
    input("Press Enter to see the wave pattern...")
    wave_pattern(flasher, waves=3)
    print()

    print("All patterns complete!")
    print("\nYou can create your own patterns by:")
    print("1. Using set_led_state('on') and set_led_state('off')")
    print("2. Using time.sleep() to control timing")
    print("3. Combining them in creative ways!")


if __name__ == "__main__":
    main()
