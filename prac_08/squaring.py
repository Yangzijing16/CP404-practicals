from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window


class SquareNumberApp(App):
    """A Kivy application to calculate the square of a user-entered number."""

    def build(self):
        """Build the application interface by loading the Kv file.

        Returns:
            The root widget loaded from 'squaring.kv'.
        """
        self.title = "Square Number"
        self.root = Builder.load_file('squaring.kv')
        return self.root

    def handle_calculate(self, value):
        """Handle the calculate action by validating input and updating output.

        Args:
            value (str): The current text from the input field.
        """
        try:
            number = float(value)  # Allow decimal input
            result = number ** 2
            self.update_output(str(result))
        except ValueError:
            self.update_output("0")

    def update_output(self, result_text):
        """Refactored method to safely update the output label.

        Centralizes all display logic for the result.

        Args:
            result_text (str): The text to display in the output label.
        """
        self.root.ids.output_label.text = result_text


# Run the application
SquareNumberApp().run()