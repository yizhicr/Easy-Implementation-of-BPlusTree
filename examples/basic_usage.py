"""
Basic usage examples for B+ Tree
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.BPlusTree import BPlusTree


def example_basic_operations():
    """Basic insert, search, and delete operations"""
    print("=" * 60)
    print("Example: Different Operations")
    print("=" * 60)
    
    # Create a B+ Tree with a specified degree (e.g., degree = 4)
    tree = BPlusTree(degree=4)
    
    # Insertion
    # Input: a value to insert
    # Output: A confirmation (e.g., True or a status message)
    # indicating that the value has been successfully inserted
    print("\nInsertion:")
    tree.insert(10)
    tree.insert(20)
    tree.insert(5)
    tree.insert(15)
    print("  Inserted: 10, 20, 5, 15")
    
    # Search
    # Input: a value to search
    # Output: True if the value exists, otherwise False
    print("\nSearch:")
    result = tree.search(15)  # True
    print(f"  search(15): {result}")
    
    # Deletion
    # Input: a value to delete
    # Output: A confirmation (e.g., True or a status message)
    # indicating that the value has been successfully deleted,
    # or an error message if the value was not found
    print("\nDeletion:")
    tree.delete(10)
    print("  Deleted: 10")
    
    # Display the values in the tree
    # Input: None
    # Output: all values in ascending order
    print("\nDisplay the values in the tree:")
    tree.display()  # Output: [5, 15, 20]


if __name__ == "__main__":
    example_basic_operations()
