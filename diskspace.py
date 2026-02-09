#!/usr/bin/env python3
"""
diskspace - Elegant macOS disk space analyzer
Find what's eating your storage and reclaim your disk.

Usage:
    python3 diskspace.py [--top N] [--verbose]
    
Options:
    --top N       Show top N items per directory (default: 5)
    --verbose     Show detailed scanning progress
    --help        Show this help message

Author: cosm00
License: MIT
"""

import os
import sys
import subprocess
import argparse
from pathlib import Path
from datetime import datetime
from typing import List, Tuple, Optional


class DiskAnalyzer:
    """Analyzes disk space usage on macOS systems."""
    
    def __init__(self, top_items: int = 5, verbose: bool = False):
        self.top_items = top_items
        self.verbose = verbose
        self.home = str(Path.home())
        
    @staticmethod
    def format_bytes(bytes_size: int) -> str:
        """Convert bytes to human-readable format."""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if bytes_size < 1024.0:
                return f"{bytes_size:.1f}{unit}"
            bytes_size /= 1024.0
        return f"{bytes_size:.1f}PB"
    
    def get_directory_size(self, path: str) -> int:
        """
        Calculate total size of a directory recursively.
        
        Args:
            path: Directory path to analyze
            
        Returns:
            Total size in bytes
        """
        total = 0
        try:
            if os.path.isfile(path):
                return os.path.getsize(path)
            
            for entry in os.scandir(path):
                try:
                    if entry.is_file(follow_symlinks=False):
                        total += entry.stat(follow_symlinks=False).st_size
                    elif entry.is_dir(follow_symlinks=False):
                        total += self.get_directory_size(entry.path)
                except (PermissionError, OSError):
                    continue
                    
        except (PermissionError, FileNotFoundError, OSError):
            pass
            
        return total
    
    def get_disk_usage(self) -> Optional[dict]:
        """
        Get overall disk usage statistics.
        
        Returns:
            Dictionary with usage stats or None on error
        """
        try:
            result = subprocess.run(
                ['df', '-h', '/'], 
                capture_output=True, 
                text=True,
                check=True
            )
            lines = result.stdout.strip().split('\n')
            
            if len(lines) > 1:
                parts = lines[1].split()
                return {
                    'total': parts[1],
                    'used': parts[2],
                    'available': parts[3],
                    'percent': parts[4]
                }
        except (subprocess.CalledProcessError, IndexError):
            pass
            
        return None
    
    def analyze_directory(self, name: str, path: str) -> Tuple[str, str, int, List[Tuple[str, int]]]:
        """
        Analyze a single directory and its contents.
        
        Args:
            name: Display name for the directory
            path: Full path to analyze
            
        Returns:
            Tuple of (name, path, total_size, top_items_list)
        """
        if self.verbose:
            print(f"  Scanning {name}...", end='\r')
            
        if not os.path.exists(path):
            return (name, path, 0, [])
        
        items = []
        try:
            for entry in os.scandir(path):
                try:
                    size = self.get_directory_size(entry.path)
                    if size > 0:
                        items.append((entry.name, size))
                except (PermissionError, OSError):
                    continue
        except PermissionError:
            return (name, path, 0, [])
        
        items.sort(key=lambda x: x[1], reverse=True)
        total_size = sum(item[1] for item in items)
        
        return (name, path, total_size, items[:self.top_items])
    
    def get_scan_locations(self) -> List[Tuple[str, str]]:
        """
        Get list of common macOS locations that consume disk space.
        
        Returns:
            List of (name, path) tuples
        """
        return [
            ("User Caches", f"{self.home}/Library/Caches"),
            ("User Logs", f"{self.home}/Library/Logs"),
            ("Application Support", f"{self.home}/Library/Application Support"),
            ("Downloads", f"{self.home}/Downloads"),
            ("Desktop", f"{self.home}/Desktop"),
            ("Trash", f"{self.home}/.Trash"),
            ("Chrome Cache", f"{self.home}/Library/Caches/Google/Chrome"),
            ("Safari Cache", f"{self.home}/Library/Caches/com.apple.Safari"),
            ("Mail Downloads", f"{self.home}/Library/Mail Downloads"),
            ("Xcode DerivedData", f"{self.home}/Library/Developer/Xcode/DerivedData"),
            ("Xcode iOS Support", f"{self.home}/Library/Developer/Xcode/iOS DeviceSupport"),
            ("iOS Simulators", f"{self.home}/Library/Developer/CoreSimulator/Devices"),
            ("Docker", f"{self.home}/Library/Containers/com.docker.docker/Data"),
            ("Homebrew Cache", f"{self.home}/Library/Caches/Homebrew"),
            ("npm Cache", f"{self.home}/.npm"),
            ("Python pip Cache", f"{self.home}/Library/Caches/pip"),
            ("VS Code Extensions", f"{self.home}/.vscode/extensions"),
            ("System Logs", "/private/var/log"),
            ("System Caches", "/Library/Caches"),
        ]
    
    def print_separator(self, char: str = "=", length: int = 70):
        """Print a separator line."""
        print(char * length)
    
    def print_header(self):
        """Print analysis header."""
        self.print_separator()
        print("diskspace - macOS Disk Space Analyzer")
        self.print_separator()
        print(f"Analysis started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    def print_disk_usage(self):
        """Print overall disk usage statistics."""
        print("💾 Overall Disk Usage:")
        usage = self.get_disk_usage()
        
        if usage:
            print(f"   Total:     {usage['total']}")
            print(f"   Used:      {usage['used']}")
            print(f"   Available: {usage['available']}")
            print(f"   Usage:     {usage['percent']}")
        else:
            print("   ⚠️  Unable to determine disk usage")
    
    def print_directory_analysis(self, name: str, path: str, total_size: int, items: List[Tuple[str, int]]):
        """Print analysis results for a single directory."""
        if total_size == 0:
            return
            
        print(f"\n📂 {name}")
        print(f"   Path: {path}")
        print(f"   Total: {self.format_bytes(total_size)}")
        
        if items:
            print(f"   Top {len(items)} items:")
            for i, (item_name, size) in enumerate(items, 1):
                percent = (size / total_size * 100) if total_size > 0 else 0
                print(f"      {i}. {self.format_bytes(size):>10s} ({percent:5.1f}%) {item_name}")
    
    def print_summary(self, results: List[Tuple[str, str, int, List]]):
        """Print summary of largest directories."""
        self.print_separator()
        print("📊 Summary - Largest Space Consumers")
        self.print_separator()
        
        sorted_results = sorted(results, key=lambda x: x[2], reverse=True)
        
        for i, (name, path, total_size, _) in enumerate(sorted_results[:15], 1):
            if total_size > 0:
                print(f"{i:2d}. {self.format_bytes(total_size):>10s}  {name}")
    
    def print_cleanup_suggestions(self):
        """Print cleanup suggestions."""
        self.print_separator()
        print("🧹 Cleanup Suggestions")
        self.print_separator()
        print("""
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
""")
    
    def analyze(self):
        """Run the full disk space analysis."""
        self.print_header()
        self.print_disk_usage()
        
        print(f"\n{'='*70}")
        print("📁 Analyzing Common Locations...")
        print('='*70)
        
        if self.verbose:
            print()
        
        locations = self.get_scan_locations()
        results = []
        
        for name, path in locations:
            result = self.analyze_directory(name, path)
            results.append(result)
            
            if not self.verbose:
                name, path, total_size, items = result
                self.print_directory_analysis(name, path, total_size, items)
        
        if self.verbose:
            print()  # Clear the scanning line
            for name, path, total_size, items in results:
                self.print_directory_analysis(name, path, total_size, items)
        
        print()
        self.print_summary(results)
        self.print_cleanup_suggestions()
        self.print_separator()


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='diskspace - Elegant macOS disk space analyzer',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  diskspace.py                 Run with default settings
  diskspace.py --top 10        Show top 10 items per directory
  diskspace.py --verbose       Show detailed scanning progress
  
For more information, visit: https://github.com/cosm00/diskspace
        """
    )
    
    parser.add_argument(
        '--top',
        type=int,
        default=5,
        metavar='N',
        help='Show top N items per directory (default: 5)'
    )
    
    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Show detailed scanning progress'
    )
    
    args = parser.parse_args()
    
    try:
        analyzer = DiskAnalyzer(top_items=args.top, verbose=args.verbose)
        analyzer.analyze()
    except KeyboardInterrupt:
        print("\n\nAnalysis interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nError during analysis: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
