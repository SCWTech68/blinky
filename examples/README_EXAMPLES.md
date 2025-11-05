# Blinky Examples

This directory contains practical examples showing how to use the NVMe LED Flasher in different scenarios.

## 📁 Example Files

### 1. `simple_flash.py` - Beginner Friendly
**What it does:** The absolute simplest way to flash an LED.
**Perfect for:** First-time users, quick testing
**Difficulty:** ⭐ Beginner

```bash
sudo python3 simple_flash.py
```

**You'll learn:**
- How to import the module
- How to create a flasher
- How to use the basic identify function

---

### 2. `list_and_flash.py` - Interactive Selection
**What it does:** Lists all NVMe devices and lets you choose which to flash.
**Perfect for:** When you don't know the device names
**Difficulty:** ⭐ Beginner

```bash
sudo python3 list_and_flash.py
```

**You'll learn:**
- How to discover available devices
- How to interact with users
- How to validate device names

---

### 3. `integration_example.py` - Real-World Usage
**What it does:** Shows how to add LED flashing to your existing code.
**Perfect for:** Developers adding this feature to their projects
**Difficulty:** ⭐⭐ Intermediate

```bash
sudo python3 integration_example.py
```

**You'll learn:**
- How to integrate into existing classes
- How to add LED flashing to disk management systems
- How to combine LED control with other operations
- Best practices for error handling

**Key Concept:** This example includes a `DiskManager` class that represents your existing code. It shows you exactly where to add the LED flashing functionality and how to integrate it with your existing drive management operations.

---

### 4. `custom_pattern.py` - Creative Patterns
**What it does:** Demonstrates custom flash patterns including SOS, heartbeat, and wave.
**Perfect for:** Creating unique identification patterns
**Difficulty:** ⭐⭐ Intermediate

```bash
sudo python3 custom_pattern.py
```

**You'll learn:**
- How to create custom timing patterns
- How to combine basic LED controls creatively
- How to make distinctive patterns for different purposes

**Patterns included:**
- **SOS Pattern**: Morse code SOS signal (• • • — — — • • •)
- **Heartbeat Pattern**: Two quick flashes with a pause (like a heartbeat)
- **Wave Pattern**: Gradually increasing and decreasing flash speed

---

## 🎓 Learning Path

### If you're a complete beginner:
1. Start with `simple_flash.py`
2. Move to `list_and_flash.py`
3. Try `custom_pattern.py` for fun
4. Study `integration_example.py` when ready to use it in your code

### If you're integrating into existing code:
1. Read `integration_example.py` carefully
2. Look at the `identify_drive()` function - this is what you'll add
3. Look at the `prepare_for_removal()` function - this shows how to combine it with existing operations
4. Copy the pattern to your code and modify as needed

### If you want to customize:
1. Start with `custom_pattern.py`
2. Study how the patterns are created
3. Create your own patterns using the same techniques
4. Share your creative patterns!

---

## 🔧 Running the Examples

### Prerequisites
```bash
# Make sure the main module is in the parent directory
cd /home/user/blinky
ls nvme_led_flasher.py  # Should exist

# Go to examples directory
cd examples
```

### Running with Python 3
```bash
# All examples need sudo for LED control
sudo python3 simple_flash.py
sudo python3 list_and_flash.py
sudo python3 integration_example.py
sudo python3 custom_pattern.py
```

### Making Examples Executable
```bash
# Make them executable
chmod +x *.py

# Run directly
sudo ./simple_flash.py
```

---

## 📝 Modifying the Examples

All examples are heavily commented! Here's how to customize them:

### Change the Device Name
Look for this line in any example:
```python
device_name = 'nvme0'  # Change this to your device
```

Change `'nvme0'` to your device (nvme1, nvme2, etc.)

### Change the Duration
Look for this line:
```python
flasher.identify_for_removal(duration=30)  # 30 seconds
```

Change `30` to however many seconds you want.

### Change the Flash Timing
Look for this line:
```python
flasher.flash_pattern(on_time=0.5, off_time=0.5, repeat=5)
```

- `on_time`: How long LED stays ON (in seconds)
- `off_time`: How long LED stays OFF (in seconds)
- `repeat`: How many times to repeat

---

## 💡 Tips

1. **Always use sudo**: LED control requires root permissions
   ```bash
   sudo python3 example.py
   ```

2. **Test on one drive first**: Make sure it works before trying multiple drives

3. **Watch the output**: The examples print helpful messages explaining what's happening

4. **Read the comments**: Every example is heavily commented to help you learn

5. **Experiment safely**: LED control doesn't affect your data - feel free to experiment!

---

## 🐛 Troubleshooting Examples

### "ModuleNotFoundError: No module named 'nvme_led_flasher'"
**Solution:** Make sure `nvme_led_flasher.py` is in the parent directory:
```bash
cd /home/user/blinky
ls nvme_led_flasher.py  # Should show the file
cd examples
sudo python3 simple_flash.py
```

### "Permission denied"
**Solution:** Remember to use sudo:
```bash
sudo python3 simple_flash.py
```

### "LED control not found"
**Solution:** Your drive might not support LED control. Try:
```bash
ls /sys/class/leds/
```
If you don't see anything related to your drive, it might not be supported.

---

## 🎯 Next Steps

After working through these examples:

1. **Integrate into your code**: Use the `integration_example.py` as a template
2. **Create your own patterns**: Use `custom_pattern.py` as inspiration
3. **Build something new**: Combine with monitoring systems, web interfaces, etc.
4. **Share your work**: If you create something cool, share it with the community!

---

## 📚 Related Documentation

- Main README: `../README.md`
- Main module: `../nvme_led_flasher.py`
- Bash script: `../nvme_led_flasher.sh`

---

**Happy flashing! 💡**
