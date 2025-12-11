# -*- coding: utf-8 -*-
"""
B+ Tree Search operations module
Handles search and node lookup operations.
"""


class SearchOperations:
    """Mixin class providing search operations for B+ Tree."""
    
    def search(self, key):
        """
        Search for a key in the B+ tree.
        
        Args:
            key: The key to search for
            
        Returns:
            bool: True if the key exists in the tree, False otherwise
        """
        if self.is_empty():
            return False
        
        leaf_node = self.find_leaf_node(self.root, key)
        return key in leaf_node.keys
    
    def find_leaf_node(self, node, key):
        """
        Find the leaf node where the given key should be located.
        
        Args:
            node: Current node being examined
            key: The key to locate
            
        Returns:
            Node: The leaf node where the key should be
        """
        if node.is_leaf:
            return node
        
        for i, item in enumerate(node.keys):
            if key < item:
                return self.find_leaf_node(node.children[i], key)
        
        return self.find_leaf_node(node.children[-1], key)
