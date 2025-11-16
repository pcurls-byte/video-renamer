"""
Hotkey Manager Module
Manages global hotkeys for the application using pynput
"""
from pynput import keyboard
import threading


class HotkeyManager:
    def __init__(self):
        """Initialize the hotkey manager"""
        self.callbacks = {}
        self.listener = None
        self.current_keys = set()
        self.running = False

    def register(self, hotkey_name, callback):
        """
        Register a callback for a hotkey
        hotkey_name: string like 'start', 'listen', 'confirm'
        callback: function to call when hotkey is pressed
        """
        self.callbacks[hotkey_name] = callback
        print(f"Registered hotkey: {hotkey_name}")

    def _on_press(self, key):
        """Handle key press events"""
        try:
            # Add key to current pressed keys
            self.current_keys.add(key)

            # Check if any hotkey combination is matched
            self._check_hotkeys()

        except Exception as e:
            print(f"Error in key press handler: {e}")

    def _on_release(self, key):
        """Handle key release events"""
        try:
            # Remove key from current pressed keys
            if key in self.current_keys:
                self.current_keys.remove(key)
        except Exception as e:
            print(f"Error in key release handler: {e}")

    def _check_hotkeys(self):
        """Check if current key combination matches any registered hotkeys"""
        # Check for Cmd+Shift+R (Start)
        if self._is_hotkey_pressed([keyboard.Key.cmd, keyboard.Key.shift, keyboard.KeyCode.from_char('r')]):
            if 'start' in self.callbacks:
                self.callbacks['start']()

        # Check for Cmd+Shift+L (Listen)
        elif self._is_hotkey_pressed([keyboard.Key.cmd, keyboard.Key.shift, keyboard.KeyCode.from_char('l')]):
            if 'listen' in self.callbacks:
                self.callbacks['listen']()

        # Check for Cmd+Shift+C (Confirm)
        elif self._is_hotkey_pressed([keyboard.Key.cmd, keyboard.Key.shift, keyboard.KeyCode.from_char('c')]):
            if 'confirm' in self.callbacks:
                self.callbacks['confirm']()

        # Check for Cmd+Shift+S (Skip)
        elif self._is_hotkey_pressed([keyboard.Key.cmd, keyboard.Key.shift, keyboard.KeyCode.from_char('s')]):
            if 'skip' in self.callbacks:
                self.callbacks['skip']()

        # Check for Cmd+Shift+Q (Quit)
        elif self._is_hotkey_pressed([keyboard.Key.cmd, keyboard.Key.shift, keyboard.KeyCode.from_char('q')]):
            if 'quit' in self.callbacks:
                self.callbacks['quit']()

    def _is_hotkey_pressed(self, keys):
        """Check if all keys in the hotkey are currently pressed"""
        for key in keys:
            if key not in self.current_keys:
                return False
        return True

    def start(self):
        """Start listening for hotkeys"""
        if self.running:
            print("Hotkey manager already running")
            return

        self.running = True
        print("\n🎹 Hotkey manager started!")
        print("Available hotkeys:")
        print("  Cmd+Shift+R - Start/Resume workflow")
        print("  Cmd+Shift+L - Listen for voice input")
        print("  Cmd+Shift+C - Confirm rename and move to next")
        print("  Cmd+Shift+S - Skip current file")
        print("  Cmd+Shift+Q - Quit application\n")

        # Start the keyboard listener in a separate thread
        self.listener = keyboard.Listener(
            on_press=self._on_press,
            on_release=self._on_release
        )
        self.listener.start()

    def stop(self):
        """Stop listening for hotkeys"""
        if self.listener:
            self.running = False
            self.listener.stop()
            print("Hotkey manager stopped")

    def wait(self):
        """Wait for the listener thread to finish"""
        if self.listener:
            self.listener.join()


# Alternative simpler implementation using pynput's GlobalHotKeys
class SimpleHotkeyManager:
    def __init__(self):
        """Initialize simple hotkey manager using GlobalHotKeys"""
        self.callbacks = {}
        self.listener = None

    def register(self, hotkey_name, callback):
        """Register a callback for a hotkey"""
        self.callbacks[hotkey_name] = callback

    def start(self):
        """Start listening for hotkeys"""
        from pynput.keyboard import GlobalHotKeys

        # Map hotkey combinations to callback functions
        hotkey_map = {
            '<cmd>+<shift>+r': lambda: self.callbacks.get('start', lambda: None)(),
            '<cmd>+<shift>+l': lambda: self.callbacks.get('listen', lambda: None)(),
            '<cmd>+<shift>+c': lambda: self.callbacks.get('confirm', lambda: None)(),
            '<cmd>+<shift>+s': lambda: self.callbacks.get('skip', lambda: None)(),
            '<cmd>+<shift>+q': lambda: self.callbacks.get('quit', lambda: None)(),
        }

        print("\n🎹 Hotkey manager started!")
        print("Available hotkeys:")
        print("  Cmd+Shift+R - Start/Resume workflow")
        print("  Cmd+Shift+L - Listen for voice input")
        print("  Cmd+Shift+C - Confirm rename and move to next")
        print("  Cmd+Shift+S - Skip current file")
        print("  Cmd+Shift+Q - Quit application\n")

        self.listener = GlobalHotKeys(hotkey_map)
        self.listener.start()

    def stop(self):
        """Stop listening for hotkeys"""
        if self.listener:
            self.listener.stop()

    def wait(self):
        """Wait for listener to finish"""
        if self.listener:
            self.listener.join()
