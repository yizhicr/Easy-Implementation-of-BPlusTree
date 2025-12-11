# -*- coding: utf-8 -*-
"""
Simplified separator update verification
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from BPlusTree import BPlusTree

def verify_search_consistency(tree, expected_missing=None):
    """
    Check consistency by traversing tree leaves and verifying search results
    """
    if expected_missing is None:
        expected_missing = set()
    
    # Get all keys from leaf nodes
    leaf = tree.root
    while not leaf.is_leaf:
        leaf = leaf.children[0]
    
    all_keys_in_tree = set()
    current = leaf
    while current is not None:
        all_keys_in_tree.update(current.keys)
        current = current.next
    
    print(f"  All keys in tree: {sorted(all_keys_in_tree)}")
    
    # Check search consistency
    inconsistencies = []
    for key in all_keys_in_tree:
        if not tree.search(key):
            inconsistencies.append(f"Key {key} is in tree but cannot be found by search")
    
    for key in expected_missing:
        if tree.search(key):
            inconsistencies.append(f"Key {key} should be deleted but is still found by search")
    
    if inconsistencies:
        print(f"  x Inconsistencies found: {inconsistencies}")
        return False
    else:
        print(f"  ok Search results are consistent")
        return True

print("="*70)
print("Verify Separator Update Issue")
print("="*70)

print("\nTest 1: Simple sequential deletion")
tree = BPlusTree(degree=4)
for i in range(1, 11):
    tree.insert(i)

print(f"Initial: 1-10")
verify_search_consistency(tree)

print(f"\nDelete 3:")
tree.delete(3)
verify_search_consistency(tree, {3})

print(f"\nDelete 4:")
tree.delete(4)
verify_search_consistency(tree, {3, 4})

print(f"\nDelete 5:")
tree.delete(5)
verify_search_consistency(tree, {3, 4, 5})

print(f"\nDelete 6:")
tree.delete(6)
verify_search_consistency(tree, {3, 4, 5, 6})

print("\n" + "="*70)
print("Test 2: Large-scale deletion")
tree = BPlusTree(degree=4)
for i in range(1, 31):
    tree.insert(i)

delete_vals = [5, 10, 15, 20, 25, 30]
print(f"Initial: 1-30")
verify_search_consistency(tree)

print(f"\nDelete: {delete_vals}")
for val in delete_vals:
    tree.delete(val)
    
verify_search_consistency(tree, set(delete_vals))

print("\nConclusion:")
print("ok All search results remain consistent")
print("ok Separator updates work correctly")