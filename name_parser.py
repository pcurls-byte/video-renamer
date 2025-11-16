"""
Name Parser Module
Converts spoken text into properly formatted filenames
"""
import re


class NameParser:
    def __init__(self):
        """Initialize the name parser"""
        # Valid roll types
        self.valid_roll_types = ['aroll', 'broll', 'a roll', 'b roll', 'a-roll', 'b-roll']

    def parse(self, spoken_text):
        """
        Parse spoken text into filename format
        Expected format: "B Roll dot Paris dot hanging out"
        Output format: "BRoll.Paris.hangingout"

        Returns: (filename, success, error_message)
        """
        if not spoken_text:
            return None, False, "No text provided"

        # Normalize the text
        text = spoken_text.lower().strip()

        # Replace common speech-to-text variations
        text = self._normalize_separators(text)

        # Split by the separator (dot/period)
        parts = [p.strip() for p in text.split('.') if p.strip()]

        if len(parts) < 3:
            return None, False, f"Expected 3 parts (Roll Type, Location, Description), got {len(parts)}"

        # Parse each part
        roll_type = self._parse_roll_type(parts[0])
        location = self._parse_location(parts[1])
        description = self._parse_description(parts[2:])  # Everything after location

        if not roll_type:
            return None, False, f"Invalid roll type: '{parts[0]}'. Use 'A Roll' or 'B Roll'"

        # Construct the filename
        filename = f"{roll_type}.{location}.{description}"

        return filename, True, None

    def _normalize_separators(self, text):
        """Normalize different ways of saying 'dot' or separator"""
        # Replace various separator words with '.'
        separators = [' dot ', ' period ', ' point ', ' / ', ' slash ']
        for sep in separators:
            text = text.replace(sep, '.')

        return text

    def _parse_roll_type(self, text):
        """Parse and normalize roll type"""
        text = text.lower().strip()

        if 'a' in text and 'roll' in text:
            return 'ARoll'
        elif 'b' in text and 'roll' in text:
            return 'BRoll'

        # Check direct matches
        if text in ['a', 'a roll', 'aroll', 'a-roll']:
            return 'ARoll'
        elif text in ['b', 'b roll', 'broll', 'b-roll']:
            return 'BRoll'

        return None

    def _parse_location(self, text):
        """Parse and normalize location"""
        # Capitalize first letter of each word
        words = text.strip().split()
        location = ''.join(word.capitalize() for word in words)
        return location

    def _parse_description(self, parts):
        """Parse and normalize description (can be multiple parts)"""
        # Join all remaining parts
        full_description = ' '.join(parts)

        # Remove spaces and special characters, keep alphanumeric
        description = ''.join(full_description.split())

        # Make it camelCase or just lowercase
        description = description.lower()

        return description

    def preview_filename(self, spoken_text):
        """
        Generate a preview of what the filename will be
        Returns: (filename, success, message)
        """
        filename, success, error = self.parse(spoken_text)

        if success:
            message = f"✓ Will rename to: {filename}"
        else:
            message = f"✗ Error: {error}"

        return filename, success, message


# Helper function for testing
def test_parser():
    """Test the name parser with various inputs"""
    parser = NameParser()

    test_cases = [
        "B Roll dot Paris dot hanging out",
        "A Roll dot Tokyo dot street food",
        "b roll dot New York dot times square",
        "BRoll dot London dot big ben",
        "a dot Berlin dot wall",
    ]

    print("Testing Name Parser:\n")
    for test in test_cases:
        filename, success, message = parser.preview_filename(test)
        print(f"Input:  '{test}'")
        print(f"Output: {message}")
        if success:
            print(f"        {filename}")
        print()


if __name__ == "__main__":
    test_parser()
