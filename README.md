# NVMe SSD LED Flasher - "Blinky"

**Version:** 1.0.0

A simple, well-documented tool to flash the LED lights on NVMe SSDs to help identify which physical drive you want to remove safely.

## 🎯 What Does This Do?

When you have multiple NVMe SSDs in your computer, it can be hard to know which physical drive corresponds to which device name (nvme0, nvme1, etc.). This tool flashes the LED light on a specific NVMe drive so you can visually identify it before removal.

## 📋 What's Included

This project includes **two versions** of the same tool:

1. **Python version** (`nvme_led_flasher.py`) - More features, easier to integrate into other Python projects
2. **Bash script** (`nvme_led_flasher.sh`) - Simpler, no dependencies beyond standard Linux tools

Both are heavily commented to help you understand how they work!

## 🔧 Requirements

- **Linux operating system** (this tool uses Linux sysfs LED controls)
- **Root/sudo access** (required to control hardware LEDs)
- **Python 3.x** (only for the Python version)
- **NVMe SSD with LED support** (not all SSDs have controllable LEDs)

## 🚀 Quick Start

### Using the Python Version

```bash
# Make the script executable (first time only)
chmod +x nvme_led_flasher.py

# Run the script with sudo
sudo python3 nvme_led_flasher.py

# Or specify a device directly
sudo python3 nvme_led_flasher.py nvme0
```

### Using the Bash Script

```bash
# The script is already executable

# List available NVMe devices
sudo ./nvme_led_flasher.sh --list

# Flash a specific device (identify for removal)
sudo ./nvme_led_flasher.sh --device nvme0

# Rapid flash for 10 seconds
sudo ./nvme_led_flasher.sh --device nvme1 --mode rapid --time 10
```

## 📖 Usage Examples

### Python Examples

#### Example 1: Simple Usage (Recommended for Beginners)

```python
#!/usr/bin/env python3
from nvme_led_flasher import NVMELedFlasher

# Create a flasher for nvme0
flasher = NVMELedFlasher('nvme0')

# Flash the LED to identify the drive for removal
# This will flash for 30 seconds with a distinctive pattern
flasher.identify_for_removal(duration=30)
```

#### Example 2: List All Devices First

```python
#!/usr/bin/env python3
from nvme_led_flasher import NVMELedFlasher

# Create a flasher instance
flasher = NVMELedFlasher()

# Get list of all NVMe devices
devices = flasher.list_available_devices()
print(f"Found NVMe devices: {devices}")

# Flash the first device
if devices:
    flasher.device_name = devices[0]
    flasher._find_led_path()
    flasher.rapid_flash(duration=5)
```

#### Example 3: Custom Flash Pattern

```python
#!/usr/bin/env python3
from nvme_led_flasher import NVMELedFlasher

# Create a flasher for nvme1
flasher = NVMELedFlasher('nvme1')

# Create a custom flash pattern:
# - 10 flashes
# - Each flash: 1 second ON, 0.5 seconds OFF
flasher.flash_pattern(on_time=1.0, off_time=0.5, repeat=10)
```

#### Example 4: Simple ON/OFF Control

```python
#!/usr/bin/env python3
import time
from nvme_led_flasher import NVMELedFlasher

# Create a flasher for nvme0
flasher = NVMELedFlasher('nvme0')

# Turn LED on
flasher.set_led_state('on')
print("LED is now ON")

# Wait 5 seconds
time.sleep(5)

# Turn LED off
flasher.set_led_state('off')
print("LED is now OFF")
```

#### Example 5: Integrating into Your Own Code

```python
#!/usr/bin/env python3
import sys
from nvme_led_flasher import NVMELedFlasher

def prepare_drive_for_removal(device_name):
    """
    This function can be inserted into your existing code.
    It flashes the drive LED so you can identify it.
    """
    print(f"Preparing {device_name} for removal...")

    # Create flasher
    flasher = NVMELedFlasher(device_name)

    # Flash the drive
    success = flasher.identify_for_removal(duration=30)

    if success:
        print(f"{device_name} is ready for removal")
        return True
    else:
        print(f"Could not flash {device_name}")
        return False

# Use in your code:
if __name__ == "__main__":
    device = sys.argv[1] if len(sys.argv) > 1 else "nvme0"
    prepare_drive_for_removal(device)
```

### Bash Script Examples

#### Example 1: Basic Usage

```bash
# Flash nvme0 with the identification pattern (30 seconds)
sudo ./nvme_led_flasher.sh --device nvme0
```

#### Example 2: List Available Devices

```bash
# Show all NVMe devices on the system
sudo ./nvme_led_flasher.sh --list
```

#### Example 3: Different Flash Modes

```bash
# Identify mode (recommended for drive removal)
sudo ./nvme_led_flasher.sh --device nvme0 --mode identify --time 30

# Rapid flash mode (quick identification)
sudo ./nvme_led_flasher.sh --device nvme1 --mode rapid --time 10

# Pulse mode (slow, steady blinking)
sudo ./nvme_led_flasher.sh --device nvme2 --mode pulse --time 20
```

#### Example 4: Short Form Commands

```bash
# Using short flags
sudo ./nvme_led_flasher.sh -d nvme0 -m rapid -t 15
```

#### Example 5: Interactive Mode

```bash
# Run without arguments to be prompted for device
sudo ./nvme_led_flasher.sh
```

## 🔍 Understanding the Code

Both scripts are heavily commented to help you learn! Here's what each major section does:

### Python Version (`nvme_led_flasher.py`)

- **Lines 1-12**: Header and imports (what the script needs to run)
- **Lines 14-41**: Class initialization (setting up the flasher)
- **Lines 43-68**: Finding LED paths (locating the LED control in your system)
- **Lines 70-91**: Listing devices (finding all NVMe drives)
- **Lines 93-123**: LED on/off control (basic LED control)
- **Lines 125-161**: Flash patterns (making the LED blink)
- **Lines 163-181**: Rapid flash (quick identification)
- **Lines 183-205**: Pulse pattern (slow blink)
- **Lines 207-245**: Identify for removal (recommended pattern)
- **Lines 248-296**: Main function (command-line interface)

### Bash Script (`nvme_led_flasher.sh`)

- **Lines 1-10**: Header and setup
- **Lines 12-54**: Helper functions for printing colored text
- **Lines 56-68**: Root permission check
- **Lines 70-84**: List NVMe devices
- **Lines 86-121**: Find LED control paths
- **Lines 123-145**: Turn LED on/off
- **Lines 147-173**: Flash patterns
- **Lines 175-185**: Rapid flash
- **Lines 187-218**: Identify for removal
- **Lines 220-249**: Help/usage information
- **Lines 251-end**: Main script logic and command-line argument parsing

## 🎓 How LED Control Works (Technical Explanation)

For educational purposes, here's how this works under the hood:

1. **LED Control Files**: Linux exposes hardware controls through special files in `/sys/class/leds/`
2. **Writing Values**: Writing `1` to a brightness file turns the LED on, `0` turns it off
3. **Finding the Right LED**: Different systems organize LEDs differently, so we search multiple locations
4. **Timing**: We use `sleep()` commands to control how long the LED stays on/off

### Example LED Control Path

```
/sys/class/leds/nvme0::activity/brightness
                  |       |          |
                  |       |          +-- Control file
                  |       +------------- LED function (activity indicator)
                  +--------------------- Device name (nvme0)
```

When you write to this file:
- `echo 1 > brightness` = LED turns ON
- `echo 0 > brightness` = LED turns OFF

## 🔒 Why Sudo/Root is Required

LED controls are considered hardware access, which requires elevated permissions for security. This prevents regular programs from randomly flashing your hardware lights.

## ⚠️ Important Notes

1. **Not All SSDs Support This**: Some NVMe SSDs don't have controllable LEDs. If your SSD doesn't support it, the script will tell you.

2. **Different Systems, Different Paths**: LED paths vary by:
   - Motherboard manufacturer
   - SSD manufacturer
   - Linux kernel version
   - The scripts search multiple locations to find the right one

3. **Safety**: This tool only controls the LED light - it doesn't modify any data or affect drive operation.

## 🐛 Troubleshooting

### "No NVMe devices found"
- Make sure you have NVMe SSDs installed
- Check that the drives are recognized: `ls /dev/nvme*`

### "LED control not found"
- Your SSD might not have a controllable LED
- Try running: `ls /sys/class/leds/` to see what LEDs are available
- Check your motherboard documentation

### "Permission denied"
- Make sure you're running the script with `sudo`
- Example: `sudo python3 nvme_led_flasher.py`

### LED Doesn't Blink
- Some enterprise SSDs have LEDs controlled by hardware/BIOS only
- Check if your drive's LED is visible when the system boots

## 📝 Version History

### Version 1.0.0 (2025-11-05)
- Initial release
- Python module with full LED control
- Bash script alternative
- Multiple flash patterns (identify, rapid, pulse)
- Comprehensive documentation
- Extensive code comments for learning

## 🤝 Contributing

This is a learning-focused project! Feel free to:
- Add new flash patterns
- Improve device detection
- Add support for other drive types (SATA SSDs, etc.)
- Enhance documentation

## 📄 License

This is free and open-source software. Use it however you like!

## 💡 Tips for Beginners

1. **Start with the Python version** - It's more user-friendly and has better error messages
2. **Read the comments** - Every section is explained in the code
3. **Try different patterns** - Experiment with different timing and patterns
4. **Test on a non-critical system first** - Make sure you understand how it works
5. **Use the identify_for_removal() function** - It's the safest and most distinctive pattern

## 🎯 Common Use Cases

### Data Center Drive Replacement
```python
# Identify the failed drive before replacement
flasher = NVMELedFlasher('nvme3')
flasher.identify_for_removal(duration=60)  # Flash for 60 seconds
```

### Home Server Maintenance
```bash
# Quick check which physical drive is nvme1
sudo ./nvme_led_flasher.sh -d nvme1 -m rapid -t 5
```

### Multi-Drive Systems
```python
# Flash each drive in sequence to map them
for device in ['nvme0', 'nvme1', 'nvme2']:
    print(f"Now flashing: {device}")
    flasher = NVMELedFlasher(device)
    flasher.rapid_flash(duration=5)
    input(f"Press Enter after noting the location of {device}...")
```

---

**Need Help?** The code is extensively commented - read through it to understand how everything works! If you're stuck, start with the Python version's `identify_for_removal()` function - it's the simplest and most effective way to identify a drive.
