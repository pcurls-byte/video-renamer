#!/usr/bin/env python3
"""
Test script to verify individual components work correctly
"""
import sys


def test_name_parser():
    """Test the name parser"""
    print("\n" + "="*60)
    print("Testing Name Parser")
    print("="*60)

    from name_parser import NameParser

    parser = NameParser()

    test_cases = [
        "B Roll dot Paris dot hanging out",
        "A Roll dot Tokyo dot street food",
        "b roll dot New York dot times square",
        "BRoll dot London dot big ben at night",
    ]

    for test in test_cases:
        filename, success, message = parser.preview_filename(test)
        print(f"\nInput:  '{test}'")
        print(f"Result: {message}")
        if success:
            print(f"Output: {filename}")

    print("\n✓ Name Parser test complete")


def test_file_manager():
    """Test the file manager with a test directory"""
    print("\n" + "="*60)
    print("Testing File Manager")
    print("="*60)

    if len(sys.argv) < 2:
        print("❌ Please provide a test folder path as argument")
        print("Usage: python3 test_components.py /path/to/test/folder")
        return

    from file_manager import FileManager

    folder = sys.argv[1]

    try:
        fm = FileManager(folder)
        print(f"✓ Found {len(fm.video_files)} video files")

        if fm.has_more_files():
            current = fm.get_current_file()
            print(f"✓ Current file: {current.name}")
            print(f"✓ Progress: {fm.get_progress()}")

        print("\n✓ File Manager test complete")
    except Exception as e:
        print(f"❌ Error: {e}")


def test_voice_listener():
    """Test the voice recognition"""
    print("\n" + "="*60)
    print("Testing Voice Listener")
    print("="*60)
    print("This will test your microphone...")

    from voice_listener import VoiceListener

    try:
        listener = VoiceListener()
        print("\n✓ Voice listener initialized")
        print("Testing microphone (say something)...")
        listener.test_microphone()
        print("\n✓ Voice Listener test complete")
    except Exception as e:
        print(f"❌ Error: {e}")


def test_video_controller():
    """Test the video controller"""
    print("\n" + "="*60)
    print("Testing Video Controller")
    print("="*60)

    from video_controller import VideoController
    from pathlib import Path

    try:
        controller = VideoController()

        # Test permissions first
        if not controller.test_permissions():
            return

        if len(sys.argv) < 2:
            print("\n✓ QuickTime permissions OK!")
            print("   To test video opening, run: python3 test_components.py /path/to/video/folder")
            return

        # Find a test video
        test_path = Path(sys.argv[1])
        if test_path.is_dir():
            videos = list(test_path.glob("*.mp4")) + list(test_path.glob("*.mov"))
            if videos:
                test_video = videos[0]
            else:
                print("❌ No video files found in directory")
                return
        else:
            test_video = test_path

        print(f"Testing with: {test_video.name}")
        print("\nOpening video...")
        controller.open_video(test_video)

        import time
        time.sleep(2)

        print("Pausing video...")
        controller.pause()

        time.sleep(1)

        print("Closing video...")
        controller.close_video()

        print("\n✓ Video Controller test complete")
    except Exception as e:
        print(f"❌ Error: {e}")


def main():
    """Run all component tests"""
    print("\n🧪 COMPONENT TESTS")
    print("="*60)

    # Always test name parser (no dependencies)
    test_name_parser()

    # Always test QuickTime permissions (critical for the app)
    test_video_controller()

    # Test file manager if folder provided
    if len(sys.argv) > 1:
        test_file_manager()

    # Ask if user wants to test voice
    print("\n" + "="*60)
    response = input("\nTest voice recognition? (y/n): ").strip().lower()
    if response == 'y':
        test_voice_listener()

    print("\n" + "="*60)
    print("✓ All tests complete!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
