# B+ Tree Implementation

A complete, production-ready B+ Tree implementation with automatic balancing, comprehensive testing, and clean modular architecture.

## Overview

B+ Trees are self-balancing tree data structures that maintain sorted data and allow searches, insertions, and deletions in logarithmic time. This implementation includes:

- **Core Operations** - Insert, Search, Delete with O(log n) complexity
- **Automatic Balancing** - Node splitting and merging to maintain tree properties
- **Configurable Degree** - Adjustable tree order for different use cases
- **Linked Leaf Nodes** - Efficient range traversal through leaf node pointers

## Quick Start

### Installation
```bash
# No external dependencies required
pip install -r requirements.txt  # Optional: for testing tools only
```

### Basic Usage
```python
from src.BPlusTree import BPlusTree

# Create a B+ tree with degree 4
tree = BPlusTree(degree=4)

# Insert key-value pairs
tree.insert(10, "value1")
tree.insert(20, "value2")
tree.insert(5, "value3")
tree.insert(10)
tree.insert(25)

# Search for keys
result = tree.search(10)
print(result)  # Output: True

# Delete keys
tree.delete(10)

# Display tree contents
tree.display()  # Output: [5, 20]
```

## API Reference

### BPlusTree Methods

| Method | Parameters | Returns | Description |
|--------|-----------|---------|-------------|
| `insert(key, value)` | key, value (optional) | bool | Insert or update a key-value pair |
| `search(key)` | key | bool | Search for a key, returns True if found |
| `delete(key)` | key | bool | Delete a key, returns True if successful |
| `display()` | - | - | Print all keys in order |
| `is_empty()` | - | bool | Check if tree is empty |

### Example: Different Operations

```python
# Create a B+ Tree with a specified degree (e.g., degree = 4)
tree = BPlusTree(degree=4)

# Insertion
# Input: a value to insert
# Output: A confirmation (e.g., True or a status message)
# indicating that the value has been successfully inserted
tree.insert(10)
tree.insert(20)
tree.insert(5)
tree.insert(15)

# Search
# Input: a value to search
# Output: True if the value exists, otherwise False
result = tree.search(15)  # True

# Deletion
# Input: a value to delete
# Output: A confirmation (e.g., True or a status message)
# indicating that the value has been successfully deleted,
# or an error message if the value was not found
tree.delete(10)

# Display the values in the tree
# Input: None
# Output: all values in ascending order
tree.display()  # Output: [5, 15, 20]
```

## Project Structure

```
CSC3170_ass3/
├── src/                          # Source code - Modular Architecture
│   ├── BPlusTree.py              # Main B+ Tree class (uses mixins)
│   ├── node.py                   # Node data structure
│   ├── search.py                 # Search operations mixin
│   ├── insert.py                 # Insertion operations mixin
│   ├── delete.py                 # Deletion operations mixin
│   ├── display.py                # Display operations mixin
│   └── utility.py                # Utility methods mixin
├── tests/
│   ├── final_test.py             # Comprehensive test suite
│   ├── comprehensive_test.py     # Detailed test cases
│   └── verify_separator_consistency.py  # Consistency checks
├── examples/
│   └── basic_usage.py            # Usage examples
├── requirements.txt              # Dependencies
└── README.md
```

## Running Tests

```bash
# Run main test suite
python tests/final_test.py

# Run comprehensive tests with detailed output
python tests/comprehensive_test.py

# Verify tree consistency
python tests/verify_separator_consistency.py
```

### Test Coverage

The test suite includes:
- Basic operations (insert, search, delete, display)
- Node splitting scenarios
- Node merging and rebalancing
- Large datasets (100+ elements)
- Edge cases (empty tree, single element)
- Different tree degrees
- Duplicate key handling
- Random order insertions

## Implementation Details

### Architecture: Mixin-Based Design

The code is organized using mixins for clean separation of concerns:

- **SearchOperations** - Finding and searching functionality
- **InsertOperations** - Insertion and node splitting logic
- **DeleteOperations** - Deletion and tree rebalancing logic
- **DisplayOperations** - Tree visualization and traversal
- **UtilityOperations** - Helper methods

### Time Complexity

| Operation | Complexity | Notes |
|-----------|-----------|-------|
| Insert | O(log n) | Includes node splitting if needed |
| Search | O(log n) | Binary search within nodes |
| Delete | O(log n) | Includes rebalancing if needed |
| Display | O(n) | Linear traversal of leaf nodes |

### Space Complexity

O(n) - where n is the number of elements in the tree

## Features

**Insert** - Add key-value pairs with automatic tree balancing  
**Search** - Find keys in O(log n) time  
**Delete** - Remove keys with automatic rebalancing  
**Flexible Degree** - Configurable tree order  
**Display** - Print all elements in sorted order  
**Automatic Balancing** - Node splitting and merging  
**Duplicate Handling** - Updates value on duplicate keys  
**Edge Case Handling** - Empty trees, single elements, etc.  

## Requirements

- Python 3.6+
- No external dependencies for core functionality

## Academic Use

This is an implementation for CSC3170 Assignment 3 at Chinese University of Hong Kong, Shenzhen (CUHKSZ).
