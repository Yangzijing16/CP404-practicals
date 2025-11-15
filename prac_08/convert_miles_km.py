from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty

# Global constant for miles to kilometers conversion factor
MILES_TO_KM = 1.60934


class ConvertMilesKm(App):
    """A Kivy application to convert miles to kilometers with increment/decrement functionality."""

    km_output = StringProperty("0.0")  # Reactive property bound to output label

    def build(self):
        """Build the application interface by loading the Kv file.

        Returns:
            The root widget loaded from 'convert_miles_km.kv'.
        """
        self.title = "Miles to Kilometers"
        self.root = Builder.load_file('convert_miles_km.kv')
        return self.root

    def handle_convert(self):
        """Handle the convert action by parsing input and updating km_output."""
        try:
            miles = float(self.root.ids.miles_input.text)
            self.km_output = f"{miles * MILES_TO_KM:.3f}"
        except ValueError:
            self.km_output = "0.0"

    def update_output(self):
        """Refactored method to update the km_output label safely.

        This centralizes output logic and is called by convert and increment actions.
        """
        self.handle_convert()

    def handle_increment(self, change):
        """Handle the increment/decrement button press event.

        Args:
            change (int): The amount to adjust the input (1 or -1).
        """
        try:
            current_value = float(self.root.ids.miles_input.text)
        except ValueError:
            current_value = 0.0

        new_value = current_value + change
        self.root.ids.miles_input.text = str(new_value)
        self.update_output()  # Use refactored method

    def handle_input_change(self, text):
        """Handle real-time text input changes in the miles field.

        Args:
            text (str): The current text in the input field.
        """
        self.update_output()  # Automatically update on typing


# Run the application
ConvertMilesKm().run()