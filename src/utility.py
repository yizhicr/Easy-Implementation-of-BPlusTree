# -*- coding: utf-8 -*-
"""
B+ Tree Utility operations module
Handles node lookup and utility methods.
"""


class UtilityOperations:
    """Mixin class providing utility operations for B+ Tree."""
    
    def is_empty(self):
        """
        Check if the B+ tree is empty.
        
        Returns:
            bool: True if tree is empty, False otherwise
        """
        return len(self.root.keys) == 0
    
    def _find_parent(self, current, child):
        """
        Find the parent node of a given child node.
        
        Args:
            current: Current node in the search
            child: The child node to find parent for
            
        Returns:
            Node: The parent node of the child, or None if not found
        """
        # If current is a leaf, it has no children, so no parent found
        if current.is_leaf:
            return None
        
        # Check if child is a direct child of current
        for i, c in enumerate(current.children):
            if c == child:
                return current
        
        # Handle case where child has no keys (e.g., during rebalancing)
        if not child.keys:
            # Child is empty, need to find it by position
            for i, c in enumerate(current.children):
                if c == child:
                    return current
            # If not found in current's children, search recursively
            for child_node in current.children:
                result = self._find_parent(child_node, child)
                if result is not None:
                    return result
            return None
        
        # Recursively search in appropriate subtree based on child's first key
        for i in range(len(current.keys)):
            if child.keys[0] < current.keys[i]:
                return self._find_parent(current.children[i], child)
        
        return self._find_parent(current.children[-1], child)
