# Video Renamer - Voice-Controlled Video File Organizer

A macOS application that streamlines your video editing workflow by allowing you to rename video files using voice commands and keyboard shortcuts.

## Features

- **Voice-controlled renaming**: Speak the filename instead of typing
- **Hotkey-driven workflow**: Control everything with keyboard shortcuts
- **Auto-sequential processing**: Automatically opens next video after renaming
- **Video preview**: Preview each video before renaming
- **Consistent naming**: Enforces your naming convention (Roll Type.Location.Description)
- **Rename logging**: Keeps track of all file renames for reference

## How It Works

1. **Start** (Cmd+Shift+R): Opens the first video in your folder
2. **Listen** (Cmd+Shift+L): Pauses video and activates voice recognition
3. **Speak**: Say something like "B Roll dot Paris dot hanging out"
4. **Confirm** (Cmd+Shift+C): Renames the file to "BRoll.Paris.hangingout.mp4" and opens the next video
5. **Repeat** until all videos are renamed!

## Installation

### Prerequisites

- macOS (tested on Monterey and later)
- Python 3.8 or higher
- QuickTime Player (pre-installed on macOS)
- Microphone access

### Setup Steps

1. **Clone or download this repository**
   ```bash
   cd ~/Desktop
   git clone <your-repo-url> video-renamer
   cd video-renamer
   ```

2. **Install Python dependencies**
   ```bash
   pip3 install -r requirements.txt
   ```

   Note: If you encounter issues installing PyAudio, try:
   ```bash
   brew install portaudio
   pip3 install pyaudio
   ```

3. **Grant necessary permissions**

   When you first run the app, macOS will ask for permissions:
   - **Microphone Access**: Required for voice recognition
   - **Accessibility Access**: Required for global hotkeys

   Go to: System Preferences → Security & Privacy → Privacy
   - Add Terminal (or your terminal app) to "Microphone"
   - Add Terminal to "Accessibility"

## Usage

### Quick Start

1. **Organize your videos**
   - Put all raw footage files in one folder
   - The app will process them in alphabetical or date order

2. **Run the application**
   ```bash
   python3 main.py /path/to/your/video/folder
   ```

   Or set a default folder in `config.py` and run:
   ```bash
   python3 main.py
   ```

3. **Use the hotkeys**
   - **Cmd+Shift+R**: Start and open first video
   - **Cmd+Shift+L**: Pause and listen for your voice
   - **Cmd+Shift+C**: Confirm rename and move to next
   - **Cmd+Shift+S**: Skip current file (no rename)
   - **Cmd+Shift+Esc**: Quit the application

### Voice Input Format

Speak in this format: `[Roll Type] dot [Location] dot [Description]`

**Examples:**
- "B Roll dot Paris dot hanging out" → `BRoll.Paris.hangingout.mp4`
- "A Roll dot Tokyo dot street food" → `ARoll.Tokyo.streetfood.mp4`
- "B Roll dot New York dot times square" → `BRoll.NewYork.timessquare.mp4`

**Tips:**
- Speak clearly and at a moderate pace
- Use "dot" or "period" to separate sections
- Roll type must be "A Roll" or "B Roll"
- Location and description can be multiple words

## Configuration

Edit `config.py` to customize:

```python
# Change default folder
DEFAULT_VIDEO_FOLDER = "/Users/yourname/Videos/RawFootage"

# Change hotkeys (if needed)
HOTKEYS = {
    'start': '<cmd>+<shift>+r',
    'listen': '<cmd>+<shift>+l',
    # ... etc
}

# Adjust settings
SETTINGS = {
    'auto_play': True,        # Auto-play videos when opened
    'sort_by': 'name',        # or 'date'
    'show_preview': True,     # Show filename preview
}
```

## Project Structure

```
video-renamer/
├── main.py                 # Main application entry point
├── config.py               # Configuration and settings
├── file_manager.py         # File operations and renaming
├── video_controller.py     # QuickTime control via AppleScript
├── voice_listener.py       # Speech recognition
├── name_parser.py          # Parse voice input to filename
├── hotkey_manager.py       # Global keyboard shortcuts
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Troubleshooting

### Microphone not working
- Check System Preferences → Security & Privacy → Microphone
- Ensure your terminal app has microphone access
- Test with: `python3 -c "from voice_listener import VoiceListener; v = VoiceListener(); v.test_microphone()"`

### Hotkeys not responding
- Check System Preferences → Security & Privacy → Accessibility
- Ensure your terminal app has accessibility access
- Try restarting the application

### QuickTime not opening videos
- Ensure QuickTime Player is installed
- Try opening a video manually in QuickTime first
- Check that video format is supported (.mp4, .mov, etc.)

### Voice recognition errors
- Requires internet connection (uses Google Speech Recognition by default)
- Speak clearly and avoid background noise
- Try adjusting `VOICE_SETTINGS` in config.py

## Workflow Tips

1. **Before starting**: Make sure all videos are in one folder
2. **Watch partially**: You don't need to watch the entire video—just enough to know what it is
3. **Keep it simple**: Use short, descriptive names
4. **Use skip**: If you're unsure about a clip, skip it and come back later
5. **Check the log**: Review `rename_log.txt` to see all your renames

## Future Enhancements

Potential improvements for v2:
- [ ] Undo last rename
- [ ] Custom naming templates
- [ ] Batch operations
- [ ] Video thumbnails in terminal
- [ ] Offline voice recognition
- [ ] Support for other video players

## License

MIT License - Feel free to modify and use as needed!

## Credits

Built with:
- [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) - Voice input
- [pynput](https://pypi.org/project/pynput/) - Hotkey management
- AppleScript - QuickTime control

---

Happy editing! 🎬
