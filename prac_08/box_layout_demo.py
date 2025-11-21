from kivy.app import App
from kivy.lang import Builder


class BoxLayoutDemo(App):
    """A simple Kivy application demonstrating a greeting interface with buttons and text input."""

    def build(self):
        """Build the application interface by loading the Kv file.

        Returns:
            The root widget loaded from 'box_layout.kv'.
        """
        self.title = "Box Layout Demo"
        self.root = Builder.load_file('box_layout.kv')
        return self.root

    def handle_greet(self):
        """Handle the greet button press event.

        Updates the output label with a personalized greeting using the name from the input field.
        """
        print("Greet button pressed")  # For testing
        name = self.root.ids.input_name.text.strip()
        if name:
            self.root.ids.output_label.text = f"Hello {name}!"
        else:
            self.root.ids.output_label.text = "Please enter your name."

    def handle_clear(self):
        """Handle the clear button press event.

        Resets the text input field and output label to their initial states.
        """
        self.root.ids.input_name.text = ""
        self.root.ids.output_label.text = "Please enter your name."


# Run the application
BoxLayoutDemo().run()