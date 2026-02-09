# diskspace

> Elegant macOS disk space analyzer - Find what's eating your storage and reclaim your disk.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.6+](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![macOS](https://img.shields.io/badge/platform-macOS-lightgrey.svg)](https://www.apple.com/macos/)

When your Mac is running out of space and you don't know why, **diskspace** quickly identifies what's consuming your disk and gives you actionable cleanup suggestions.

## Features

✨ **Simple** - One command, clear results  
🎯 **Focused** - Scans common macOS space hogs  
📊 **Informative** - Shows exact sizes and percentages  
🧹 **Actionable** - Provides safe cleanup commands  
⚡ **Fast** - Analyzes gigabytes in seconds  
🔒 **Safe** - Read-only analysis, never deletes anything  

## Quick Start

```bash
# Clone the repository
git clone https://github.com/cosm00/diskspace.git
cd diskspace

# Run the analyzer
python3 diskspace.py
```

That's it! No dependencies, no installation required.

## Example Output

```
============================================================
diskspace - macOS Disk Space Analyzer
============================================================
Analysis started: 2026-02-08 20:01:45

💾 Overall Disk Usage:
   Total:     500GB
   Used:      487GB
   Available: 13GB
   Usage:     97%

======================================================================
📁 Analyzing Common Locations...
======================================================================

📂 Xcode DerivedData
   Path: /Users/cosm00/Library/Developer/Xcode/DerivedData
   Total: 37.5GB
   Top 5 items:
      1.     25.0GB ( 66.7%) CompilationCache.noindex
      2.     10.3GB ( 27.5%) Runner-eenwntbfgskltvfyorjjcfmiqnpk
      3.      2.1GB (  5.6%) ModuleCache.noindex
      4.    107.5MB (  0.3%) test-fuvhnbqqitqvbncckvzfucyimhbd
      5.     37.8MB (  0.1%) SymbolCache.noindex

📂 Docker
   Path: /Users/cosm00/Library/Containers/com.docker.docker/Data
   Total: 28.3GB
   Top 5 items:
      1.     25.1GB ( 88.7%) vms
      2.      3.2GB ( 11.3%) docker.raw

📂 User Caches
   Path: /Users/cosm00/Library/Caches
   Total: 8.2GB
   Top 5 items:
      1.      4.1GB ( 50.0%) com.apple.Safari
      2.      2.8GB ( 34.1%) Google
      3.      1.1GB ( 13.4%) com.spotify.client
      4.    150.2MB (  1.8%) CloudKit
      5.     89.5MB (  1.1%) com.apple.helpd

======================================================================
📊 Summary - Largest Space Consumers
======================================================================
 1.     37.5GB  Xcode DerivedData
 2.     28.3GB  Docker
 3.     12.5GB  Application Support
 4.      8.2GB  User Caches
 5.      2.9GB  Trash
 6.      2.2GB  Downloads
 7.    175.6MB  User Logs
 8.     36.7MB  System Logs

======================================================================
🧹 Cleanup Suggestions
======================================================================

Safe to clear (review first):
  • User Caches: ~/Library/Caches/*
  • Browser Caches: Chrome, Safari caches
  • Trash: ~/.Trash/*
  • Old Downloads: ~/Downloads/*
  • Homebrew Cache: ~/Library/Caches/Homebrew/*

Developer-specific (if applicable):
  • Xcode DerivedData: ~/Library/Developer/Xcode/DerivedData/*
  • Old iOS Simulators: ~/Library/Developer/CoreSimulator/Devices/*
  • Docker: docker system prune -a

Quick cleanup commands:
  # Empty trash
  rm -rf ~/.Trash/*
  
  # Clear user caches (review first!)
  rm -rf ~/Library/Caches/*
  
  # Clear browser caches
  rm -rf ~/Library/Caches/Google/Chrome/*
  rm -rf ~/Library/Caches/com.apple.Safari/*
  
  # Homebrew cleanup
  brew cleanup -s
  
  # Docker cleanup
  docker system prune -a
  
  # npm cache
  npm cache clean --force

⚠️  Always review files before deleting!
⚠️  Back up important data first!
======================================================================
```

## Usage

### Basic Usage

```bash
# Run with default settings (shows top 5 items per directory)
python3 diskspace.py
```

### Advanced Options

```bash
# Show top 10 items per directory
python3 diskspace.py --top 10

# Show verbose scanning progress
python3 diskspace.py --verbose

# Combine options
python3 diskspace.py --top 15 --verbose

# Show help
python3 diskspace.py --help
```

## What It Analyzes

**diskspace** scans common macOS locations that tend to accumulate large amounts of data:

### User Directories
- **Caches** - Application caches (browsers, apps)
- **Logs** - Application log files
- **Application Support** - App data storage
- **Downloads** - Your downloads folder
- **Desktop** - Files on your desktop
- **Trash** - Items in trash bin

### Developer Directories (if present)
- **Xcode DerivedData** - Build artifacts (often 20-50GB)
- **iOS Simulators** - Simulator runtime data
- **Docker** - Container images and volumes
- **Homebrew Cache** - Package manager cache
- **npm Cache** - Node.js package cache
- **pip Cache** - Python package cache
- **VS Code Extensions** - Editor extensions

### System Directories
- **System Logs** - `/private/var/log`
- **System Caches** - `/Library/Caches`

## Common Space Hogs & Solutions

### Xcode DerivedData (20-50GB)
Xcode build artifacts that can be safely deleted.
```bash
rm -rf ~/Library/Developer/Xcode/DerivedData/*
```

### Docker (10-40GB)
Old images, containers, and volumes.
```bash
docker system prune -a
```

### Browser Caches (5-10GB)
Chrome, Safari, and other browser caches.
```bash
rm -rf ~/Library/Caches/Google/Chrome/*
rm -rf ~/Library/Caches/com.apple.Safari/*
```

### iOS Backups (5-10GB each)
Old iPhone/iPad backups you may not need.
```bash
# List backups first
ls -lh ~/Library/Application\ Support/MobileSync/Backup/

# Delete specific backup
rm -rf ~/Library/Application\ Support/MobileSync/Backup/<backup-id>
```

### Homebrew Cache (1-5GB)
Downloaded package files.
```bash
brew cleanup -s
```

### Old Downloads (varies)
Files you downloaded and forgot about.
```bash
# Review first!
ls -lhS ~/Downloads/

# Then delete manually or:
# rm ~/Downloads/<specific-file>
```

## Safety Notes

⚠️ **diskspace is read-only** - It never deletes anything automatically.

⚠️ **Always review before deleting** - Look at what's in a directory before running `rm -rf`.

⚠️ **Back up important data** - If you're unsure, make a backup first.

⚠️ **Some caches regenerate** - Caches will be rebuilt as needed, but may slow down apps temporarily.

⚠️ **Xcode DerivedData is safe to delete** - Xcode will rebuild it when needed, but initial builds will be slower.

## Requirements

- **macOS** - Designed for macOS systems
- **Python 3.6+** - Usually pre-installed on macOS
- **No external dependencies** - Uses only Python standard library

## Installation

### Option 1: Direct Download
```bash
# Download and run
curl -O https://raw.githubusercontent.com/cosm00/diskspace/main/diskspace.py
python3 diskspace.py
```

### Option 2: Clone Repository
```bash
git clone https://github.com/cosm00/diskspace.git
cd diskspace
python3 diskspace.py
```

### Option 3: Make it Global
```bash
# Clone repository
git clone https://github.com/cosm00/diskspace.git
cd diskspace

# Make executable
chmod +x diskspace.py

# Add to PATH (add this to ~/.zshrc or ~/.bash_profile)
export PATH="$PATH:/path/to/diskspace"

# Now you can run from anywhere
diskspace.py
```

## Troubleshooting

### "Permission denied" errors
Some system directories require elevated permissions to scan. This is normal - the script will skip them and continue.

### Script runs slowly
Large directories (like Xcode DerivedData) take time to scan. Use `--verbose` to see progress.

### Numbers don't add up to total disk usage
The script only scans common locations. Use macOS's built-in **Storage Management** (About This Mac → Storage) for a complete breakdown.

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Author

Created by [cosm00](https://github.com/cosm00)

## Acknowledgments

Inspired by the frustration of running out of disk space and macOS not making it easy to find the culprits.

---

**Star this repo if it helped you reclaim disk space!** ⭐
