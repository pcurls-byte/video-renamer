"""
Video Controller Module
Controls video playback using AppleScript to interact with QuickTime Player
"""
import subprocess
import time
from pathlib import Path


class VideoController:
    def __init__(self):
        """Initialize the video controller"""
        self.current_video_path = None
        self.is_playing = False

    def open_video(self, video_path):
        """Open a video file in QuickTime Player"""
        video_path = Path(video_path).resolve()

        if not video_path.exists():
            raise FileNotFoundError(f"Video file not found: {video_path}")

        self.current_video_path = str(video_path)

        # AppleScript to open video in QuickTime
        script = f'''
        tell application "QuickTime Player"
            activate
            open POSIX file "{self.current_video_path}"
        end tell
        '''

        try:
            subprocess.run(['osascript', '-e', script], check=True, capture_output=True)
            self.is_playing = True
            print(f"Opened video: {video_path.name}")
            return True
        except subprocess.CalledProcessError as e:
            print(f"Error opening video: {e}")
            return False

    def play(self):
        """Play the current video"""
        script = '''
        tell application "QuickTime Player"
            tell front document
                play
            end tell
        end tell
        '''

        try:
            subprocess.run(['osascript', '-e', script], check=True, capture_output=True)
            self.is_playing = True
            print("Video playing")
            return True
        except subprocess.CalledProcessError as e:
            print(f"Error playing video: {e}")
            return False

    def pause(self):
        """Pause the current video"""
        script = '''
        tell application "QuickTime Player"
            tell front document
                pause
            end tell
        end tell
        '''

        try:
            subprocess.run(['osascript', '-e', script], check=True, capture_output=True)
            self.is_playing = False
            print("Video paused")
            return True
        except subprocess.CalledProcessError as e:
            print(f"Error pausing video: {e}")
            return False

    def close_video(self):
        """Close the current video without saving"""
        script = '''
        tell application "QuickTime Player"
            close front document
        end tell
        '''

        try:
            subprocess.run(['osascript', '-e', script], check=True, capture_output=True)
            print("Video closed")
            self.current_video_path = None
            self.is_playing = False
            return True
        except subprocess.CalledProcessError as e:
            print(f"Error closing video: {e}")
            return False

    def quit_player(self):
        """Quit QuickTime Player"""
        script = '''
        tell application "QuickTime Player"
            quit
        end tell
        '''

        try:
            subprocess.run(['osascript', '-e', script], check=True, capture_output=True)
            print("QuickTime Player quit")
            return True
        except subprocess.CalledProcessError as e:
            print(f"Error quitting player: {e}")
            return False

    def get_duration(self):
        """Get the duration of the current video"""
        script = '''
        tell application "QuickTime Player"
            tell front document
                get duration
            end tell
        end tell
        '''

        try:
            result = subprocess.run(['osascript', '-e', script], check=True, capture_output=True, text=True)
            duration = float(result.stdout.strip())
            return duration
        except Exception as e:
            print(f"Error getting duration: {e}")
            return None
