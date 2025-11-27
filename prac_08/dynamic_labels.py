from kivy.app import App
from kivy.lang import Builder
from kivy.uix.label import Label


class DynamicLabelsApp(App):
    """A Kivy application to dynamically create labels from a list of names."""

    def __init__(self, **kwargs):
        """Initialize the application with a list of names.

        Args:
            **kwargs: Additional keyword arguments passed to the App class.
        """
        super().__init__(**kwargs)
        self.names = ["Alice", "Bob", "Charlie", "Diana"]

    def build(self):
        """Build and return the root widget of the application.

        Loads the Kv file and dynamically adds labels by calling display_labels().

        Returns:
            The root widget loaded from 'dynamic_labels.kv'.
        """
        self.title = "Dynamic Labels"
        self.root = Builder.load_file('dynamic_labels.kv')
        self.display_labels()
        return self.root

    def display_labels(self):
        """Create and add a Label widget for each name in self.names to the main layout."""
        for name in self.names:
            label = Label(text=name)
            self.root.ids.main.add_widget(label)


# Run the application
DynamicLabelsApp().run()