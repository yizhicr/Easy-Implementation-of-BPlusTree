# -*- coding: utf-8 -*-
"""
B+ Tree Deletion operations module
Handles deletion, node merging, and rebalancing operations.
"""


class DeleteOperations:
    """Mixin class providing deletion operations for B+ Tree."""
    
    def delete(self, key):
        """
        Delete a key from the B+ tree.
        
        Args:
            key: The key to delete
            
        Returns:
            bool: True if deletion was successful, False if key not found
        """
        if self.is_empty():
            return False
        
        leaf_node = self.find_leaf_node(self.root, key)
        
        if key not in leaf_node.keys:
            return False
        
        pos = leaf_node.keys.index(key)
        leaf_node.keys.pop(pos)
        leaf_node.values.pop(pos)
        
        if leaf_node == self.root:
            return True
        
        if len(leaf_node.keys) < self.min_keys:
            self._rebalance_leaf(leaf_node)
        
        return True
    
    def _rebalance_leaf(self, leaf_node):
        """
        Rebalance a leaf node after deletion if it has too few keys.
        
        Args:
            leaf_node: The leaf node to rebalance
        """
        parent = self._find_parent(self.root, leaf_node)
        
        # Find position of leaf in parent
        pos = 0
        while pos < len(parent.children) and parent.children[pos] != leaf_node:
            pos += 1
        
        # Try to borrow from left sibling
        if pos > 0:
            left_sibling = parent.children[pos - 1]
            if len(left_sibling.keys) > self.min_keys:
                leaf_node.keys.insert(0, left_sibling.keys.pop())
                leaf_node.values.insert(0, left_sibling.values.pop())
                parent.keys[pos - 1] = leaf_node.keys[0]
                return
        
        # Try to borrow from right sibling
        if pos < len(parent.children) - 1:
            right_sibling = parent.children[pos + 1]
            if len(right_sibling.keys) > self.min_keys:
                leaf_node.keys.append(right_sibling.keys.pop(0))
                leaf_node.values.append(right_sibling.values.pop(0))
                parent.keys[pos] = right_sibling.keys[0]
                return
        
        # Merge with sibling
        if pos > 0:
            left_sibling = parent.children[pos - 1]
            left_sibling.keys.extend(leaf_node.keys)
            left_sibling.values.extend(leaf_node.values)
            left_sibling.next = leaf_node.next
            parent.keys.pop(pos - 1)
            parent.children.pop(pos)
        else:
            right_sibling = parent.children[pos + 1]
            leaf_node.keys.extend(right_sibling.keys)
            leaf_node.values.extend(right_sibling.values)
            leaf_node.next = right_sibling.next
            parent.keys.pop(pos)
            parent.children.pop(pos + 1)
        
        if parent == self.root and len(parent.keys) == 0:
            if len(parent.children) > 0:
                self.root = parent.children[0]
        elif len(parent.keys) < self.min_keys:
            self._rebalance_internal(parent)
    
    def _rebalance_internal(self, internal_node):
        """
        Rebalance an internal node after deletion if it has too few keys.
        
        Args:
            internal_node: The internal node to rebalance
        """
        if internal_node == self.root:
            if len(internal_node.keys) == 0 and len(internal_node.children) > 0:
                self.root = internal_node.children[0]
            return
        
        parent = self._find_parent(self.root, internal_node)
        
        # Find position of internal node in parent
        pos = 0
        while pos < len(parent.children) and parent.children[pos] != internal_node:
            pos += 1
        
        # Try to borrow from left sibling
        if pos > 0:
            left_sibling = parent.children[pos - 1]
            if len(left_sibling.keys) > self.min_keys:
                internal_node.keys.insert(0, parent.keys[pos - 1])
                parent.keys[pos - 1] = left_sibling.keys.pop()
                internal_node.children.insert(0, left_sibling.children.pop())
                return
        
        # Try to borrow from right sibling
        if pos < len(parent.children) - 1:
            right_sibling = parent.children[pos + 1]
            if len(right_sibling.keys) > self.min_keys:
                internal_node.keys.append(parent.keys[pos])
                parent.keys[pos] = right_sibling.keys.pop(0)
                internal_node.children.append(right_sibling.children.pop(0))
                return
        
        # Merge with sibling
        if pos > 0:
            left_sibling = parent.children[pos - 1]
            left_sibling.keys.append(parent.keys[pos - 1])
            left_sibling.keys.extend(internal_node.keys)
            left_sibling.children.extend(internal_node.children)
            parent.keys.pop(pos - 1)
            parent.children.pop(pos)
        else:
            right_sibling = parent.children[pos + 1]
            internal_node.keys.append(parent.keys[pos])
            internal_node.keys.extend(right_sibling.keys)
            internal_node.children.extend(right_sibling.children)
            parent.keys.pop(pos)
            parent.children.pop(pos + 1)
        
        if len(parent.keys) < self.min_keys:
            self._rebalance_internal(parent)
