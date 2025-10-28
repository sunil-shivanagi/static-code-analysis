"""
Inventory Management System
Cleaned using Pylint, Bandit, and Flake8 static analysis
"""

import json
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    filename="inventory.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Global inventory dictionary
stock_data = {}


def add_item(item="default", qty=0, logs=None):
    """Add or update an item in the inventory."""
    if logs is None:
        logs = []

    # Validate inputs
    if not isinstance(item, str) or not isinstance(qty, (int, float)):
        logging.warning("Invalid item or quantity type.")
        return

    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")
    logging.info("Added %s of %s", qty, item)


def remove_item(item, qty):
    """Remove a quantity of an item from the inventory."""
    try:
        if item not in stock_data:
            raise KeyError(f"{item} not found in inventory")
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
        logging.info("Removed %s of %s", qty, item)
    except KeyError as error:
        logging.error(error)
    except TypeError as error:
        logging.error(error)


def get_qty(item):
    """Return the current quantity of an item."""
    return stock_data.get(item, 0)


def load_data(file_path="inventory.json"):
    """Load inventory data from a JSON file."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            loaded_data = json.load(file)
        stock_data.clear()
        stock_data.update(loaded_data)
        logging.info("Data loaded successfully from file.")
    except (FileNotFoundError, json.JSONDecodeError) as error:
        logging.error(error)


def save_data(file_path="inventory.json"):
    """Save inventory data to a JSON file."""
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(stock_data, file, indent=4)
        logging.info("Data saved successfully to file.")
    except OSError as error:
        logging.error(error)


def print_data():
    """Display all items and their quantities."""
    print("Items Report")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")


def check_low_items(threshold=5):
    """Return items with quantity below the given threshold."""
    return [item for item, qty in stock_data.items() if qty < threshold]


def main():
    """Main driver function."""
    add_item("apple", 10)
    add_item("banana", 2)
    add_item("orange", 5)
    remove_item("apple", 3)
    print(f"Apple stock: {get_qty('apple')}")
    print(f"Low items: {check_low_items()}")
    save_data()
    load_data()
    print_data()
    logging.info("Program completed successfully.")


if __name__ == "__main__":
    main()
