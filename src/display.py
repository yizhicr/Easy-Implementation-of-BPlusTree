# -*- coding: utf-8 -*-
"""
B+ Tree Display operations module
Handles tree visualization and traversal.
"""


class DisplayOperations:
    """Mixin class providing display operations for B+ Tree."""
    
    def display(self):
        """Display the B+ tree structure in a readable format."""
        if self.is_empty():
            print("Tree is empty")
            return
        
        self._display_leaf_values()
    
    def _display_leaf_values(self):
        """
        Traverse leaf nodes and display all keys/values.
        This method uses the linked list structure of leaf nodes for efficient traversal.
        """
        # Find the leftmost leaf node
        node = self.root
        while not node.is_leaf:
            node = node.children[0]
        
        # Traverse through linked leaf nodes
        values = []
        while node is not None:
            values.extend(node.keys)
            node = node.next
        
        print(values)
                
    def _display_helper(self, node, level):
        """
        Helper function to recursively display tree structure level by level.
        
        Args:
            node: Current node to display
            level: Current depth level (used for indentation)
        """
        indent = "  " * level
        
        if node.is_leaf:
            print(f"{indent}Leaf: {node.keys}")
        else:
            print(f"{indent}Internal: {node.keys}")
            for i, child in enumerate(node.children):
                self._display_helper(child, level + 1)
