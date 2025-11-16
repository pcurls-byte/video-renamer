"""
Configuration file for Video Renamer Application
"""
import os

# Hotkey combinations (using pynput format)
# These use Cmd (Command) key on macOS
HOTKEYS = {
    'start': '<cmd>+<shift>+r',      # Start/Resume the workflow
    'listen': '<cmd>+<shift>+l',      # Pause and start listening
    'confirm': '<cmd>+<shift>+c',     # Confirm rename and move to next
    'skip': '<cmd>+<shift>+s',        # Skip current file without renaming
    'quit': '<cmd>+<shift>+<esc>'    # Quit the application (Changed from Q to avoid macOS logout!)
}

# Supported video file extensions
VIDEO_EXTENSIONS = ['.mp4', '.mov', '.avi', '.mkv', '.m4v']

# Default folder path (user will be prompted if not set)
DEFAULT_VIDEO_FOLDER = None  # Set this to your typical folder, e.g., "/Users/yourname/Videos/RawFootage"

# Application settings
SETTINGS = {
    'show_preview': True,              # Show filename preview before confirming
    'auto_play': True,                 # Automatically play video when opened
    'sort_by': 'name',                 # Sort files by 'name' or 'date'
    'log_renames': True,               # Keep a log of all renames
    'log_file': 'rename_log.txt'       # Log file name
}

# Voice recognition settings
VOICE_SETTINGS = {
    'language': 'en-US',               # Language for speech recognition
    'timeout': 10,                     # Max seconds to wait for speech
    'phrase_time_limit': 15            # Max seconds for phrase
}
