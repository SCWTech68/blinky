#!/bin/bash
################################################################################
# NVMe SSD LED Flasher Script
# Version: 1.0.0
# Description: Bash script to flash/blink the LED light on NVMe SSDs
#              to help identify drives for safe removal.
################################################################################

# Set script to exit on any error
set -e

# Color codes for better terminal output (optional, makes it easier to read)
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color (reset)

################################################################################
# Function: print_header
# Description: Prints a formatted header message
# Arguments:
#   $1 - The message to print
################################################################################
print_header() {
    echo -e "${BLUE}========================================${NC}"
    echo -e "${BLUE}$1${NC}"
    echo -e "${BLUE}========================================${NC}"
}

################################################################################
# Function: print_error
# Description: Prints an error message in red
# Arguments:
#   $1 - The error message to print
################################################################################
print_error() {
    echo -e "${RED}ERROR: $1${NC}" >&2
}

################################################################################
# Function: print_success
# Description: Prints a success message in green
# Arguments:
#   $1 - The success message to print
################################################################################
print_success() {
    echo -e "${GREEN}$1${NC}"
}

################################################################################
# Function: print_info
# Description: Prints an informational message in yellow
# Arguments:
#   $1 - The info message to print
################################################################################
print_info() {
    echo -e "${YELLOW}$1${NC}"
}

################################################################################
# Function: check_root
# Description: Checks if the script is running with root/sudo privileges
#              LED control typically requires root access
# Returns: 0 if root, exits script if not root
################################################################################
check_root() {
    # Check if effective user ID is 0 (root)
    if [ "$EUID" -ne 0 ]; then
        print_error "This script must be run with sudo or as root"
        echo "Try: sudo $0 $@"
        exit 1
    fi
}

################################################################################
# Function: list_nvme_devices
# Description: Lists all NVMe devices found in /dev/
# Returns: Prints list of NVMe devices (nvme0, nvme1, etc.)
################################################################################
list_nvme_devices() {
    # Find all NVMe device files (nvme*n1 pattern)
    # The 'n1' suffix indicates namespace 1 (the actual storage)
    local devices=$(ls /dev/nvme*n1 2>/dev/null | sed 's|/dev/||g' | sed 's|n1$||g' | sort -u)

    # Check if any devices were found
    if [ -z "$devices" ]; then
        print_error "No NVMe devices found"
        exit 1
    fi

    # Print the list of devices
    echo "$devices"
}

################################################################################
# Function: find_led_path
# Description: Finds the LED control file path for a given NVMe device
# Arguments:
#   $1 - Device name (e.g., nvme0)
# Returns: Prints the path to the LED control file, or empty if not found
################################################################################
find_led_path() {
    local device=$1
    local led_path=""

    # Method 1: Look in /sys/class/leds/ for device-specific LED
    # LED paths typically look like: /sys/class/leds/nvme0::activity/brightness
    for path in /sys/class/leds/*${device}*/brightness; do
        if [ -f "$path" ]; then
            led_path="$path"
            break
        fi
    done

    # Method 2: Check block device LED path
    if [ -z "$led_path" ] && [ -f "/sys/class/block/${device}/device/led" ]; then
        led_path="/sys/class/block/${device}/device/led"
    fi

    # Method 3: Check NVMe class LED path
    if [ -z "$led_path" ] && [ -f "/sys/class/nvme/${device}/led" ]; then
        led_path="/sys/class/nvme/${device}/led"
    fi

    # Method 4: Look for any LED associated with the device in sysfs
    if [ -z "$led_path" ]; then
        local sys_path=$(find /sys/devices -name "*${device}*" -type d 2>/dev/null | head -1)
        if [ -n "$sys_path" ]; then
            local brightness=$(find "$sys_path" -name "brightness" 2>/dev/null | head -1)
            if [ -f "$brightness" ]; then
                led_path="$brightness"
            fi
        fi
    fi

    # Print the found path (or empty string)
    echo "$led_path"
}

################################################################################
# Function: set_led
# Description: Turn the LED on or off
# Arguments:
#   $1 - LED path (file path to the LED control)
#   $2 - State: "on" (1) or "off" (0)
# Returns: 0 on success, 1 on failure
################################################################################
set_led() {
    local led_path=$1
    local state=$2
    local value

    # Convert state to numeric value (1 for on, 0 for off)
    case "$state" in
        on|1|ON)
            value=1
            ;;
        off|0|OFF)
            value=0
            ;;
        *)
            print_error "Invalid LED state: $state (use 'on' or 'off')"
            return 1
            ;;
    esac

    # Try to write the value to the LED control file
    if echo "$value" > "$led_path" 2>/dev/null; then
        return 0
    else
        print_error "Failed to set LED state"
        return 1
    fi
}

################################################################################
# Function: flash_led
# Description: Flash the LED in a pattern
# Arguments:
#   $1 - LED path
#   $2 - Number of flashes (how many times to blink)
#   $3 - On time in seconds (how long LED stays on)
#   $4 - Off time in seconds (how long LED stays off)
################################################################################
flash_led() {
    local led_path=$1
    local count=$2
    local on_time=$3
    local off_time=$4

    print_info "Flashing LED $count times (${on_time}s ON, ${off_time}s OFF)"

    # Loop for the specified number of flashes
    for ((i=1; i<=count; i++)); do
        # Turn LED ON
        set_led "$led_path" "on" || return 1

        # Wait while LED is on
        sleep "$on_time"

        # Turn LED OFF
        set_led "$led_path" "off" || return 1

        # Wait while LED is off (skip on last iteration)
        if [ $i -lt $count ]; then
            sleep "$off_time"
        fi
    done

    print_success "Flash pattern completed!"
    return 0
}

################################################################################
# Function: rapid_flash
# Description: Rapidly flash the LED for quick identification
# Arguments:
#   $1 - LED path
#   $2 - Duration in seconds
################################################################################
rapid_flash() {
    local led_path=$1
    local duration=$2

    print_info "Rapid flashing for ${duration} seconds"

    # Calculate number of flashes (0.2 seconds per cycle)
    local count=$((duration * 5))

    # Execute rapid flash (0.1s on, 0.1s off)
    flash_led "$led_path" "$count" 0.1 0.1
}

################################################################################
# Function: identify_for_removal
# Description: Run a distinctive identification pattern for drive removal
#              Pattern: 3 quick flashes, then pause, repeat
# Arguments:
#   $1 - LED path
#   $2 - Duration in seconds (default: 30)
################################################################################
identify_for_removal() {
    local led_path=$1
    local duration=${2:-30}  # Default to 30 seconds if not specified

    print_header "IDENTIFYING DRIVE FOR SAFE REMOVAL"
    print_info "LED will flash for ${duration} seconds"
    print_info "Watch for the flashing drive, then you can safely remove it"
    echo ""

    # Calculate end time
    local end_time=$(($(date +%s) + duration))

    # Run the distinctive pattern until time runs out
    while [ $(date +%s) -lt $end_time ]; do
        # Three quick flashes
        for ((i=1; i<=3; i++)); do
            set_led "$led_path" "on"
            sleep 0.2
            set_led "$led_path" "off"
            sleep 0.2
        done

        # Longer pause between sequences
        sleep 1.0
    done

    # Make sure LED is off when done
    set_led "$led_path" "off"

    print_success "Identification complete. You may now safely remove the drive."
}

################################################################################
# Function: show_usage
# Description: Display help information for using this script
################################################################################
show_usage() {
    cat << EOF
Usage: $0 [OPTIONS] [DEVICE]

Flash the LED on an NVMe SSD to identify it for safe removal.

OPTIONS:
    -h, --help              Show this help message
    -l, --list              List available NVMe devices
    -d, --device DEVICE     Specify device name (e.g., nvme0)
    -m, --mode MODE         Flash mode: identify, rapid, pulse
    -t, --time SECONDS      Duration in seconds (default: 30)

MODES:
    identify    Distinctive 3-flash pattern (recommended for removal)
    rapid       Rapid flashing for quick identification
    pulse       Slow pulse pattern

EXAMPLES:
    # List all NVMe devices
    sudo $0 --list

    # Identify nvme0 for removal (30 seconds)
    sudo $0 --device nvme0

    # Rapid flash nvme1 for 10 seconds
    sudo $0 --device nvme1 --mode rapid --time 10

    # Use short form
    sudo $0 -d nvme0 -m identify -t 60

EOF
}

################################################################################
# MAIN SCRIPT EXECUTION
################################################################################

# Default values
DEVICE=""
MODE="identify"  # Default mode
DURATION=30      # Default duration in seconds

# Parse command-line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -h|--help)
            show_usage
            exit 0
            ;;
        -l|--list)
            print_header "Available NVMe Devices"
            list_nvme_devices
            exit 0
            ;;
        -d|--device)
            DEVICE="$2"
            shift 2
            ;;
        -m|--mode)
            MODE="$2"
            shift 2
            ;;
        -t|--time)
            DURATION="$2"
            shift 2
            ;;
        *)
            # If no flag, assume it's a device name
            if [ -z "$DEVICE" ]; then
                DEVICE="$1"
            fi
            shift
            ;;
    esac
done

# Check if running as root
check_root

# If no device specified, show available devices and prompt
if [ -z "$DEVICE" ]; then
    print_header "Available NVMe Devices"
    DEVICES=$(list_nvme_devices)
    echo "$DEVICES"
    echo ""
    echo -n "Enter device name to flash: "
    read DEVICE
fi

# Validate device exists
if [ ! -e "/dev/${DEVICE}n1" ]; then
    print_error "Device /dev/${DEVICE}n1 not found"
    echo "Available devices:"
    list_nvme_devices
    exit 1
fi

# Find LED path for the device
print_info "Looking for LED control for device: $DEVICE"
LED_PATH=$(find_led_path "$DEVICE")

# Check if LED path was found
if [ -z "$LED_PATH" ]; then
    print_error "LED control not found for device $DEVICE"
    print_info "This device may not support LED control"
    print_info "Alternatively, the LED might be controlled through hardware/BIOS"
    exit 1
fi

print_success "Found LED control at: $LED_PATH"
echo ""

# Execute the requested mode
case "$MODE" in
    identify)
        identify_for_removal "$LED_PATH" "$DURATION"
        ;;
    rapid)
        rapid_flash "$LED_PATH" "$DURATION"
        set_led "$LED_PATH" "off"  # Turn off when done
        ;;
    pulse)
        # Pulse pattern: 1 second on, 1 second off
        count=$((DURATION / 2))
        flash_led "$LED_PATH" "$count" 1.0 1.0
        set_led "$LED_PATH" "off"  # Turn off when done
        ;;
    *)
        print_error "Invalid mode: $MODE"
        show_usage
        exit 1
        ;;
esac

exit 0
