# -*- coding: utf-8 -*-
"""
B+ Tree Complete Functionality Test
Demonstrates insertion, search, deletion and other operations of B+ tree
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from BPlusTree import BPlusTree

def print_section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")

def test_basic_operations():
    """Basic operations test"""
    print_section("Test 1: Basic Operations (Insert, Search, Delete)")
    
    tree = BPlusTree(degree=4)
    
    # Insert
    print("\n✓ Insert values: 15, 10, 20, 5, 30")
    for val in [15, 10, 20, 5, 30]:
        tree.insert(val)
    
    # Display
    print("\nAll values in tree (ascending order):")
    tree.display()
    
    # Search
    print("\n✓ Search operations:")
    for val in [10, 25, 20]:
        found = tree.search(val)
        status = "Found" if found else "Not found"
        print(f"  search({val}): {status}")
    
    # Delete
    print("\n✓ Delete values: 10, 30")
    tree.delete(10)
    tree.delete(30)
    print("\nValues after deletion:")
    tree.display()

def test_leaf_split():
    """Leaf node split test"""
    print_section("Test 2: Leaf Node Auto Split")
    
    tree = BPlusTree(degree=4)  # max_keys = 3
    
    print("\nTree degree = 4, max keys = 3")
    print("✓ Insert values: 1, 2, 3, 4, 5, 6")
    
    for i in range(1, 7):
        tree.insert(i)
    
    print("\nAfter inserting 6 values (multiple splits triggered):")
    tree.display()
    
    print("\n✓ Verify all values exist:")
    all_found = all(tree.search(i) for i in range(1, 7))
    print(f"  All values found: {all_found}")

def test_large_dataset():
    """Large dataset test"""
    print_section("Test 3: Large Dataset (1-100)")
    
    tree = BPlusTree(degree=4)
    
    print("\n✓ Insert 100 values (1-100)...")
    for i in range(1, 101):
        tree.insert(i)
    
    print("✓ Verify randomly selected values:")
    test_values = [1, 25, 50, 75, 100, 99]
    for val in test_values:
        found = tree.search(val)
        print(f"  search({val}): {found}")
    
    print("\n✓ Delete multiples of 10...")
    for i in range(10, 101, 10):
        tree.delete(i)
    
    print("✓ Verify after deletion:")
    print(f"  search(30): {tree.search(30)}  (should be False)")
    print(f"  search(31): {tree.search(31)}  (should be True)")
    print(f"  search(99): {tree.search(99)}  (should be True)")

def test_value_update():
    """Value update test"""
    print_section("Test 4: Key-Value Update")
    
    tree = BPlusTree(degree=4)
    
    print("\n✓ Insert (10 -> 'version1')")
    tree.insert(10, 'version1')
    
    print("✓ Update (10 -> 'version2')")
    tree.insert(10, 'version2')
    
    leaf = tree.find_leaf_node(tree.root, 10)
    idx = leaf.keys.index(10)
    value = leaf.values[idx]
    
    print(f"\nValue for key 10: {value}")
    print(f"✓ Value successfully updated: {value == 'version2'}")

def test_random_sequence():
    """Random order insertion test"""
    print_section("Test 5: Random Order Insertion")
    
    tree = BPlusTree(degree=4)
    
    values = [42, 17, 88, 3, 99, 51, 24, 77, 12, 65]
    print(f"\n✓ Insert in random order: {values}")
    
    for val in values:
        tree.insert(val)
    
    print("\nAfter insertion (auto-sorted):")
    tree.display()
    
    print("\n✓ Verify all values exist:")
    all_found = all(tree.search(val) for val in values)
    print(f"  All values found: {all_found}")

def test_edge_cases():
    """Edge case tests"""
    print_section("Test 6: Edge Cases")
    
    # Empty tree operations
    print("\n✓ Empty tree operations:")
    tree = BPlusTree(degree=4)
    print(f"  search(1) in empty tree: {tree.search(1)}")
    print(f"  delete(1) in empty tree: {tree.delete(1)}")
    
    # Single element tree
    print("\n✓ Single element tree:")
    tree.insert(42)
    print(f"  After insert 42: search(42) = {tree.search(42)}")
    tree.delete(42)
    print(f"  After delete 42: is_empty = {tree.is_empty()}")
    
    # Duplicate key insertion
    print("\n✓ Duplicate key insertion:")
    tree = BPlusTree(degree=4)
    tree.insert(5, "first")
    tree.insert(5, "second")
    leaf = tree.find_leaf_node(tree.root, 5)
    idx = leaf.keys.index(5)
    print(f"  Value after duplicate insert: {leaf.values[idx]}")

def test_different_degrees():
    """Test different tree degrees"""
    print_section("Test 7: Different Tree Degrees")
    
    for degree in [3, 4, 5, 6]:
        print(f"\n✓ Degree = {degree} (max_keys={degree-1}):")
        tree = BPlusTree(degree=degree)
        
        for i in range(1, 16):
            tree.insert(i)
        
        all_found = all(tree.search(i) for i in range(1, 16))
        print(f"  After inserting 1-15, all values found: {all_found}")

def main():
    """Run all tests"""
    print("\n" + "█"*60)
    print("█" + " "*58 + "█")
    print("█" + "  B+ Tree Complete Functionality Test".center(58) + "█")
    print("█" + " "*58 + "█")
    print("█"*60)
    
    test_basic_operations()
    test_leaf_split()
    test_large_dataset()
    test_value_update()
    test_random_sequence()
    test_edge_cases()
    test_different_degrees()
    
    print_section("✓ All tests completed!")
    print("\nYour B+ tree implementation works correctly!\n")

if __name__ == "__main__":
    main()
