# -*- coding: utf-8 -*-
"""
B+ Tree Node module
Defines the Node class used in B+ Tree implementation.
"""


class Node:
    """
    Represents a node in the B+ tree.
    
    Attributes:
        is_leaf (bool): True if this is a leaf node, False for internal nodes
        keys (list): List of keys stored in this node
        values (list): List of values corresponding to keys (only used in leaf nodes)
        children (list): List of child node references (only used in internal nodes)
        next (Node): Pointer to next leaf node (only used in leaf nodes for linked list)
    """
    
    def __init__(self, is_leaf=False):
        """
        Initialize a new B+ tree node.
        
        Args:
            is_leaf (bool): Whether this node is a leaf node. Defaults to False.
        """
        self.is_leaf = is_leaf
        self.keys = []
        self.values = []
        self.children = []
        self.next = None
        
    def __str__(self):
        """String representation of the node."""
        if self.is_leaf:
            return f"LeafNode(keys={self.keys}, values={self.values})"
        else:
            return f"InternalNode(keys={self.keys}, children_count={len(self.children)})"
