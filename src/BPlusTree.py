# -*- coding: utf-8 -*-
"""
B+ Tree Implementation

A complete B+ Tree implementation with support for insertion, deletion,
searching, and range queries. This module provides the main BPlusTree class
that combines all operations into a unified interface.

Example:
    >>> tree = BPlusTree(degree=4)
    >>> tree.insert(10, "value1")
    >>> tree.search(10)
    True
    >>> tree.delete(10)
    True
"""

try:
    # Relative imports when used as a package
    from .node import Node
    from .search import SearchOperations
    from .insert import InsertOperations
    from .delete import DeleteOperations
    from .display import DisplayOperations
    from .utility import UtilityOperations
except ImportError:
    # Absolute imports when imported directly
    from node import Node
    from search import SearchOperations
    from insert import InsertOperations
    from delete import DeleteOperations
    from display import DisplayOperations
    from utility import UtilityOperations


class BPlusTree(
    SearchOperations,
    InsertOperations,
    DeleteOperations,
    DisplayOperations,
    UtilityOperations
):
    """
    B+ Tree implementation using mixin-based architecture.
    
    A B+ Tree is a self-balancing tree data structure that maintains sorted data
    and allows searches, sequential access, insertions, and deletions in logarithmic time.
    
    Attributes:
        root (Node): The root node of the tree
        degree (int): The order/degree of the B+ tree
        max_keys (int): Maximum number of keys in a node
        min_keys (int): Minimum number of keys in a node (for non-root)
    """
    
    def __init__(self, degree=4):
        """
        Initialize a B+ Tree.
        
        Args:
            degree (int): The order/degree of the tree. Determines the maximum number
                         of children a node can have. Defaults to 4.
                         
        Note:
            - max_keys = degree - 1
            - min_keys = (degree + 1) // 2 - 1
        """
        self.root = Node(is_leaf=True)
        self.degree = degree
        self.max_keys = degree - 1
        self.min_keys = (degree + 1) // 2 - 1