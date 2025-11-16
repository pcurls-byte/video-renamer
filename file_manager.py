"""
File Manager Module
Handles video file scanning, queue management, and renaming operations
"""
import os
from pathlib import Path
from datetime import datetime
import config


class FileManager:
    def __init__(self, folder_path):
        """Initialize the file manager with a target folder"""
        self.folder_path = Path(folder_path)
        self.video_files = []
        self.current_index = 0
        self.processed_files = set()

        if not self.folder_path.exists():
            raise ValueError(f"Folder does not exist: {folder_path}")

        self.scan_folder()

    def scan_folder(self):
        """Scan folder for video files and populate the queue"""
        all_files = []

        for ext in config.VIDEO_EXTENSIONS:
            all_files.extend(self.folder_path.glob(f"*{ext}"))

        # Sort files based on config setting
        if config.SETTINGS['sort_by'] == 'date':
            all_files.sort(key=lambda f: f.stat().st_mtime)
        else:
            all_files.sort()

        self.video_files = all_files
        print(f"Found {len(self.video_files)} video files in {self.folder_path}")

        return len(self.video_files)

    def get_current_file(self):
        """Get the current file in the queue"""
        if self.current_index < len(self.video_files):
            return self.video_files[self.current_index]
        return None

    def get_next_file(self):
        """Move to next file and return it"""
        self.current_index += 1
        return self.get_current_file()

    def rename_current_file(self, new_name):
        """Rename the current file with validation"""
        current_file = self.get_current_file()

        if not current_file:
            raise ValueError("No current file to rename")

        # Ensure new_name has the same extension
        if not new_name.endswith(current_file.suffix):
            new_name = f"{new_name}{current_file.suffix}"

        new_path = self.folder_path / new_name

        # Check for conflicts
        if new_path.exists() and new_path != current_file:
            # Add timestamp to make it unique
            timestamp = datetime.now().strftime("%H%M%S")
            name_parts = new_name.rsplit('.', 1)
            new_name = f"{name_parts[0]}_{timestamp}.{name_parts[1]}"
            new_path = self.folder_path / new_name
            print(f"Warning: File exists, renaming to {new_name}")

        # Perform the rename
        try:
            current_file.rename(new_path)
            print(f"Renamed: {current_file.name} → {new_name}")

            # Log the rename if enabled
            if config.SETTINGS['log_renames']:
                self.log_rename(current_file.name, new_name)

            # Update the file in our list
            self.video_files[self.current_index] = new_path
            self.processed_files.add(new_path)

            return new_path
        except Exception as e:
            print(f"Error renaming file: {e}")
            raise

    def skip_current_file(self):
        """Skip current file without renaming"""
        current_file = self.get_current_file()
        if current_file:
            print(f"Skipped: {current_file.name}")
            self.processed_files.add(current_file)

    def log_rename(self, old_name, new_name):
        """Log rename operation to file"""
        log_path = self.folder_path / config.SETTINGS['log_file']
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(log_path, 'a') as f:
            f.write(f"{timestamp} | {old_name} → {new_name}\n")

    def has_more_files(self):
        """Check if there are more files to process"""
        return self.current_index < len(self.video_files)

    def get_progress(self):
        """Get current progress as a string"""
        total = len(self.video_files)
        current = self.current_index + 1 if self.has_more_files() else total
        return f"{current}/{total}"
