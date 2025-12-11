# -*- coding: utf-8 -*-
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from BPlusTree import BPlusTree

def test_basic_insertion_and_search():
    """Test basic insertion and search operations"""
    print("=" * 50)
    print("Test 1: Basic Insertion and Search")
    print("=" * 50)
    
    tree = BPlusTree(degree=4)
    
    # Insert values
    values = [10, 20, 5, 15, 30]
    print(f"Inserting values: {values}")
    for val in values:
        tree.insert(val)
    
    # Search for values
    print("\nSearch results:")
    for val in values:
        result = tree.search(val)
        print(f"  Search({val}): {result}")
    
    # Search for non-existent values
    for val in [1, 25, 100]:
        result = tree.search(val)
        print(f"  Search({val}): {result}")
    
    print("\nLeaf nodes display:")
    tree.display()
    print()

def test_leaf_node_split():
    """Test leaf node splitting"""
    print("=" * 50)
    print("Test 2: Leaf Node Split")
    print("=" * 50)
    
    tree = BPlusTree(degree=4)  # max_keys = 3
    
    # Insert enough values to trigger leaf split
    values = [10, 20, 30, 40]
    print(f"Inserting values: {values} (degree=4, max_keys=3)")
    for val in values:
        tree.insert(val)
    
    print("After insertion:")
    tree.display()
    
    # Verify all values still exist
    print("\nVerifying all values exist:")
    for val in values:
        result = tree.search(val)
        print(f"  Search({val}): {result}")
    print()

def test_multiple_splits():
    """Test multiple leaf node splits"""
    print("=" * 50)
    print("Test 3: Multiple Leaf Node Splits")
    print("=" * 50)
    
    tree = BPlusTree(degree=4)  # max_keys = 3
    
    # Insert more values to trigger multiple splits
    values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"Inserting values: {values}")
    for val in values:
        tree.insert(val)
    
    print("After insertion:")
    tree.display()
    
    print("\nVerifying all values exist:")
    all_exist = all(tree.search(val) for val in values)
    print(f"All values in tree: {all_exist}")
    print()

def test_deletion_basic():
    """Test basic deletion"""
    print("=" * 50)
    print("Test 4: Basic Deletion")
    print("=" * 50)
    
    tree = BPlusTree(degree=4)
    
    values = [10, 20, 30, 40, 50]
    print(f"Inserting values: {values}")
    for val in values:
        tree.insert(val)
    
    print("Tree before deletion:")
    tree.display()
    
    # Delete some values
    delete_values = [20, 50]
    print(f"\nDeleting values: {delete_values}")
    for val in delete_values:
        tree.delete(val)
    
    print("Tree after deletion:")
    tree.display()
    
    print("\nVerifying deletion:")
    for val in delete_values:
        result = tree.search(val)
        print(f"  Search({val}) [should be False]: {result}")
    
    remaining = [v for v in values if v not in delete_values]
    print(f"\nVerifying remaining values exist: {remaining}")
    for val in remaining:
        result = tree.search(val)
        print(f"  Search({val}): {result}")
    print()

def test_update_value():
    """Test updating existing key with new value"""
    print("=" * 50)
    print("Test 5: Update Existing Key")
    print("=" * 50)
    
    tree = BPlusTree(degree=4)
    
    print("Insert (10, value_a)")
    tree.insert(10, "value_a")
    
    # Update the value
    print("Update with insert (10, value_b)")
    tree.insert(10, "value_b")
    
    print("Verifying tree contains only one key 10:")
    leaf = tree.find_leaf_node(tree.root, 10)
    print(f"  Leaf node: {leaf}")
    tree.display()
    print()

def test_duplicate_insertions():
    """Test inserting duplicate values"""
    print("=" * 50)
    print("Test 6: Duplicate Insertions")
    print("=" * 50)
    
    tree = BPlusTree(degree=4)
    
    print("Inserting: 10, 20, 10, 30, 20")
    tree.insert(10)
    tree.insert(20)
    tree.insert(10)  # Duplicate
    tree.insert(30)
    tree.insert(20)  # Duplicate
    
    print("Tree after insertions (duplicates should update):")
    tree.display()
    
    print("\nVerifying key count:")
    leaf = tree.root
    while not leaf.is_leaf:
        leaf = leaf.children[0]
    print(f"  Leaf keys: {leaf.keys}")
    print(f"  Key count: {len(leaf.keys)} (should be 3)")
    print()

def test_empty_tree_operations():
    """Test operations on empty tree"""
    print("=" * 50)
    print("Test 7: Empty Tree Operations")
    print("=" * 50)
    
    tree = BPlusTree(degree=4)
    
    print("Search in empty tree:")
    result = tree.search(10)
    print(f"  Search(10): {result}")
    
    print("\nDelete from empty tree:")
    result = tree.delete(10)
    print(f"  Delete(10): {result}")
    
    print("\nDisplay empty tree:")
    tree.display()
    print()

def test_single_element():
    """Test single element operations"""
    print("=" * 50)
    print("Test 8: Single Element Operations")
    print("=" * 50)
    
    tree = BPlusTree(degree=4)
    
    print("Insert single element: 42")
    tree.insert(42)
    
    print("Tree with single element:")
    tree.display()
    
    print("\nDelete the only element:")
    tree.delete(42)
    tree.display()
    print()

def test_large_dataset():
    """Test with larger dataset"""
    print("=" * 50)
    print("Test 9: Large Dataset (1-50)")
    print("=" * 50)
    
    tree = BPlusTree(degree=4)
    
    values = list(range(1, 51))
    print(f"Inserting values 1-50...")
    for val in values:
        tree.insert(val)
    
    print("Tree after insertion:")
    tree.display()
    
    print("\nVerifying all values exist:")
    all_exist = all(tree.search(val) for val in values)
    print(f"All 50 values found: {all_exist}")
    
    # Delete every 5th element
    delete_vals = [i for i in range(5, 51, 5)]
    print(f"\nDeleting every 5th element: {delete_vals}")
    for val in delete_vals:
        tree.delete(val)
    
    print("Tree after deletion:")
    tree.display()
    print()

def test_reverse_order_insertion():
    """Test inserting in reverse order"""
    print("=" * 50)
    print("Test 10: Reverse Order Insertion")
    print("=" * 50)
    
    tree = BPlusTree(degree=4)
    
    values = [50, 40, 30, 20, 10]
    print(f"Inserting in reverse order: {values}")
    for val in values:
        tree.insert(val)
    
    print("Tree after insertion:")
    tree.display()
    
    print("\nVerifying all values exist:")
    for val in values:
        result = tree.search(val)
        print(f"  Search({val}): {result}")
    print()

def test_different_degrees():
    """Test with different tree degrees"""
    print("=" * 50)
    print("Test 11: Different Tree Degrees")
    print("=" * 50)
    
    for degree in [3, 4, 5]:
        tree = BPlusTree(degree=degree)
        print(f"\nDegree: {degree}, Max keys: {tree.max_keys}, Min keys: {tree.min_keys}")
        
        values = list(range(1, 11))
        print(f"Inserting {values}...")
        for val in values:
            tree.insert(val)
        
        print("Tree display:")
        tree.display()
        
        all_exist = all(tree.search(val) for val in values)
        print(f"All values found: {all_exist}")

if __name__ == "__main__":
    test_basic_insertion_and_search()
    test_leaf_node_split()
    test_multiple_splits()
    test_deletion_basic()
    test_update_value()
    test_duplicate_insertions()
    test_empty_tree_operations()
    test_single_element()
    test_large_dataset()
    test_reverse_order_insertion()
    test_different_degrees()
    
    print("=" * 50)
    print("All tests completed!")
    print("=" * 50)
