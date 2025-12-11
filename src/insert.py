# -*- coding: utf-8 -*-
"""
B+ Tree Insertion operations module
Handles insertion, node splitting, and related operations.
"""

try:
    from .node import Node
except ImportError:
    from node import Node


class InsertOperations:
    """Mixin class providing insertion operations for B+ Tree."""
    
    def insert(self, key, value=None):
        """
        Insert a key-value pair into the B+ tree.
        
        Args:
            key: The key to insert
            value: The value associated with the key. If None, key is used as value.
            
        Returns:
            bool: True if insertion was successful
        """
        if value is None:
            value = key
        
        if self.is_empty():
            self.root = Node(is_leaf=True)
            self.root.keys.append(key)
            self.root.values.append(value)
            return True
        
        # Find the correct leaf node
        leaf_node = self.find_leaf_node(self.root, key)
        
        # Check if key already exists - update it
        if key in leaf_node.keys:
            pos = leaf_node.keys.index(key)
            leaf_node.values[pos] = value
            return True
        
        # Insert key-value pair in sorted position
        self.insert_in_leaf(leaf_node, key, value)
        
        # Check if node overflows and split if necessary
        if len(leaf_node.keys) > self.max_keys:
            self._split_leaf_node(leaf_node)
            
        return True
    
    def insert_in_leaf(self, leaf_node, key, value):
        """
        Insert a key-value pair in the correct position in a leaf node.
        
        Args:
            leaf_node: The leaf node to insert into
            key: The key to insert
            value: The value to insert
        """
        pos = 0
        while pos < len(leaf_node.keys) and leaf_node.keys[pos] < key:
            pos += 1
            
        if pos < len(leaf_node.keys) and leaf_node.keys[pos] == key:
            leaf_node.values[pos] = value
            return
        
        leaf_node.keys.insert(pos, key)
        leaf_node.values.insert(pos, value)
    
    def _split_leaf_node(self, leaf_node):
        """
        Split a leaf node that has exceeded max keys.
        
        Args:
            leaf_node: The leaf node to split
        """
        split_index = (self.max_keys + 1) // 2
        
        new_leaf = Node(is_leaf=True)
        
        new_leaf.keys = leaf_node.keys[split_index:]
        new_leaf.values = leaf_node.values[split_index:]
        leaf_node.keys = leaf_node.keys[:split_index]
        leaf_node.values = leaf_node.values[:split_index]
        
        # Set up the linked list pointers
        new_leaf.next = leaf_node.next
        leaf_node.next = new_leaf
        
        promoted_key = new_leaf.keys[0]
        
        self._insert_in_parent(leaf_node, promoted_key, new_leaf)
    
    def _split_internal_node(self, internal_node):
        """
        Split an internal node that has exceeded max keys.
        
        Args:
            internal_node: The internal node to split
        """
        split_index = (self.max_keys + 1) // 2
        
        new_internal = Node(is_leaf=False)
        
        promoted_key = internal_node.keys[split_index]
        
        new_internal.keys = internal_node.keys[split_index + 1:]
        new_internal.children = internal_node.children[split_index + 1:]
        internal_node.keys = internal_node.keys[:split_index]
        internal_node.children = internal_node.children[:split_index + 1]
        
        self._insert_in_parent(internal_node, promoted_key, new_internal)
    
    def _insert_in_parent(self, left_node, key, right_node):
        """
        Insert a key and right child pointer into parent node.
        
        Args:
            left_node: The left child node
            key: The key to be promoted to parent
            right_node: The right child node
        """
        if self.root == left_node:
            new_root = Node(is_leaf=False)
            new_root.keys.append(key)
            new_root.children.append(left_node)
            new_root.children.append(right_node)
            self.root = new_root
            return
        
        parent = self._find_parent(self.root, left_node)
        
        # Find the correct position to insert the key
        pos = 0
        while pos < len(parent.keys) and key > parent.keys[pos]:
            pos += 1
            
        parent.keys.insert(pos, key)
        parent.children.insert(pos + 1, right_node)
        
        if len(parent.keys) > self.max_keys:
            self._split_internal_node(parent)
