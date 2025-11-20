#!/usr/bin/env python3
"""
Video Renamer Application
Main orchestrator for the voice-controlled video renaming workflow
"""
import sys
import time
from pathlib import Path

from file_manager import FileManager
from video_controller import VideoController
from voice_listener import VoiceListener
from name_parser import NameParser
from hotkey_manager import SimpleHotkeyManager
import config


class VideoRenamerApp:
    def __init__(self, video_folder):
        """Initialize the application"""
        self.video_folder = video_folder
        self.file_manager = FileManager(video_folder)
        self.video_controller = VideoController()
        self.voice_listener = VoiceListener()
        self.name_parser = NameParser()
        self.hotkey_manager = SimpleHotkeyManager()

        # Application state
        self.is_running = False
        self.current_spoken_text = None
        self.current_filename = None

        # Register hotkey callbacks
        self._register_hotkeys()

    def _register_hotkeys(self):
        """Register all hotkey callbacks"""
        self.hotkey_manager.register('start', self.on_start)
        self.hotkey_manager.register('listen', self.on_listen)
        self.hotkey_manager.register('confirm', self.on_confirm)
        self.hotkey_manager.register('skip', self.on_skip)
        self.hotkey_manager.register('quit', self.on_quit)

    def on_start(self):
        """Handle Start/Resume hotkey - Open first/current video"""
        print("\n" + "="*60)
        print("▶️  START/RESUME pressed")
        print("="*60)

        if not self.file_manager.has_more_files():
            print("✓ All files processed!")
            return

        current_file = self.file_manager.get_current_file()
        if current_file:
            print(f"Progress: {self.file_manager.get_progress()}")
            print(f"Opening: {current_file.name}")
            self.video_controller.open_video(current_file)

            if config.SETTINGS['auto_play']:
                time.sleep(0.5)  # Give QuickTime a moment to open
                self.video_controller.play()
        else:
            print("No more files to process")

    def on_listen(self):
        """Handle Listen hotkey - Pause video and start listening"""
        print("\n" + "="*60)
        print("🎤 LISTEN pressed")
        print("="*60)

        # Pause the video
        self.video_controller.pause()

        # Listen for voice input
        self.current_spoken_text = self.voice_listener.listen()

        if self.current_spoken_text:
            # Parse the spoken text into a filename
            filename, success, message = self.name_parser.preview_filename(self.current_spoken_text)

            print(f"\n{message}")

            if success:
                self.current_filename = filename
                print(f"\n💡 Press Cmd+Shift+C to CONFIRM and move to next video")
                print(f"💡 Press Cmd+Shift+L to RETRY voice input")
            else:
                print(f"\n💡 Press Cmd+Shift+L to RETRY")
                self.current_filename = None
        else:
            print("\n❌ No speech detected or recognition failed")
            print(f"💡 Press Cmd+Shift+L to RETRY")

    def on_confirm(self):
        """Handle Confirm hotkey - Rename file and move to next"""
        print("\n" + "="*60)
        print("✓ CONFIRM pressed")
        print("="*60)

        if not self.current_filename:
            print("❌ No filename to confirm. Press Cmd+Shift+L to listen first.")
            return

        try:
            # Close the current video first to release file handle
            self.video_controller.close_video()
            time.sleep(0.5)  # Wait for QuickTime to release the file handle

            # Rename the current file
            new_path = self.file_manager.rename_current_file(self.current_filename)
            print(f"✓ Successfully renamed to: {new_path.name}")

            # Move to next file
            next_file = self.file_manager.get_next_file()

            # Reset state
            self.current_filename = None
            self.current_spoken_text = None

            # Open next video
            if next_file:
                print(f"\nProgress: {self.file_manager.get_progress()}")
                print(f"Opening next: {next_file.name}")
                time.sleep(0.5)
                self.video_controller.open_video(next_file)

                if config.SETTINGS['auto_play']:
                    time.sleep(0.5)
                    self.video_controller.play()
            else:
                print("\n🎉 All files processed! Great work!")
                print("Press Cmd+Shift+Q to quit the application")

        except Exception as e:
            print(f"❌ Error during rename: {e}")

    def on_skip(self):
        """Handle Skip hotkey - Skip current file without renaming"""
        print("\n" + "="*60)
        print("⏭️  SKIP pressed")
        print("="*60)

        self.file_manager.skip_current_file()

        # Close current video
        self.video_controller.close_video()
        time.sleep(0.3)

        # Move to next file
        next_file = self.file_manager.get_next_file()

        # Reset state
        self.current_filename = None
        self.current_spoken_text = None

        # Open next video
        if next_file:
            print(f"Progress: {self.file_manager.get_progress()}")
            print(f"Opening next: {next_file.name}")
            time.sleep(0.5)
            self.video_controller.open_video(next_file)

            if config.SETTINGS['auto_play']:
                time.sleep(0.5)
                self.video_controller.play()
        else:
            print("\n🎉 All files processed!")
            print("Press Cmd+Shift+Q to quit")

    def on_quit(self):
        """Handle Quit hotkey - Exit the application"""
        print("\n" + "="*60)
        print("👋 QUIT pressed - Shutting down...")
        print("="*60)

        self.stop()

    def start(self):
        """Start the application"""
        self.is_running = True

        print("\n" + "="*60)
        print("🎬 VIDEO RENAMER APPLICATION")
        print("="*60)
        print(f"Folder: {self.video_folder}")
        print(f"Total files: {len(self.file_manager.video_files)}")
        print("\n💡 Press Cmd+Shift+R to START the workflow")

        # Start the hotkey manager
        self.hotkey_manager.start()

        # Keep the application running
        try:
            self.hotkey_manager.wait()
        except KeyboardInterrupt:
            print("\nReceived interrupt signal")
            self.stop()

    def stop(self):
        """Stop the application"""
        if not self.is_running:
            return

        self.is_running = False

        # Clean up
        try:
            self.video_controller.close_video()
        except Exception:
            pass  # Ignore errors during cleanup

        self.hotkey_manager.stop()

        print("\n✓ Application stopped")
        print("Goodbye! 👋\n")

        sys.exit(0)


def main():
    """Main entry point"""
    print("\n🎬 Welcome to Video Renamer!")
    print("="*60)

    # Get video folder from user
    if len(sys.argv) > 1:
        video_folder = sys.argv[1]
    else:
        if config.DEFAULT_VIDEO_FOLDER:
            video_folder = config.DEFAULT_VIDEO_FOLDER
        else:
            video_folder = input("Enter the path to your video folder: ").strip()

    # Validate folder
    if not Path(video_folder).exists():
        print(f"❌ Error: Folder not found: {video_folder}")
        sys.exit(1)

    # Create and start the application
    try:
        app = VideoRenamerApp(video_folder)
        app.start()
    except KeyboardInterrupt:
        print("\n\nExiting...")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
