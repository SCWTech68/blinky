# Changelog

All notable changes to the Blinky NVMe LED Flasher project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-11-05

### Added
- Initial release of NVMe LED Flasher
- Python module (`nvme_led_flasher.py`) with full LED control functionality
- Bash script alternative (`nvme_led_flasher.sh`) for shell-based usage
- Multiple flash patterns:
  - `identify_for_removal()` - Distinctive 3-flash pattern for drive identification
  - `rapid_flash()` - Quick flashing for fast identification
  - `pulse_pattern()` - Slow, steady pulsing
  - `flash_pattern()` - Customizable flash timing
- Device discovery and listing functionality
- LED control path auto-detection across multiple system configurations
- Comprehensive documentation in README.md
- Extensive code comments for educational purposes
- Command-line interface for both Python and Bash versions
- Multiple usage examples for beginners
- Error handling and permission checking
- Support for custom flash patterns and timing

### Documentation
- Complete README.md with usage examples
- Inline code comments explaining every section
- Troubleshooting guide
- Technical explanation of LED control mechanisms
- Version control documentation

## Version Numbering

This project uses Semantic Versioning (semver):
- **MAJOR** version (1.x.x): Incompatible API changes
- **MINOR** version (x.1.x): New functionality, backwards compatible
- **PATCH** version (x.x.1): Bug fixes, backwards compatible

### Future Plans
- Support for SATA SSD LED control
- Configuration file support
- Web interface for remote management
- Integration with monitoring systems
- Additional flash patterns
- Multi-drive simultaneous flashing
