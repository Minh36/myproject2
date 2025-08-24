class TreeNode:
    def __init__(self, value, color, left=None, right=None):
        self.value = value
        self.color = color      
        self.left = left       
        self.right = right      

    def __repr__(self):
        return f"TreeNode(value={self.value}, color='{self.color}')"
