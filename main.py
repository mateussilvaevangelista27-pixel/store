from data.storage import StorageManager
from ui.screen import Layout, Text, Input, Button, create_screen

def initialize_application() -> None:
    """
    Initializes the database storage and sets up the primary UI structure.
    Prints the resulting visual structure representation.
    """
    # Initialize the data storage component
    storage = StorageManager()
    all_items = storage.get_all_items()
    item_count = len(all_items)

    # Define the UI layout structure
    main_layout = Layout(
        id="main_container",
        children=[
            Text(id="header_title", value="My Virtual Store Manager"),
            Text(id="item_counter", value=f"Current Items: {item_count}"),
            Input(id="new_item_name", placeholder="Product Name"),
            Input(id="new_item_price", placeholder="Price ($)"),
            Button(id="add_item_action", value="Add New Product")
        ]
    )

    # Conceptualize the main screen representation
    main_screen = create_screen("dashboard", main_layout)

    # Output representation for AI interpretation
    print(f"Initialized application with {item_count} items.")
    print("UI structure defined:")
    print(f"Root Layout ID: {main_screen.id}")
    for child in main_screen.children:
        print(f" - Element: {type(child).__name__}, ID: {child.id}, Value: {repr(child.value)}")

if __name__ == "__main__":
    initialize_application()