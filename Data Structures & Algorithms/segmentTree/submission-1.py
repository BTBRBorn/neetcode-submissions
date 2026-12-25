class SegmentTreeNode:
    def __init__(self, range_sum, L, R):
        self.range_sum = range_sum
        self.left = None
        self.right = None
        self.L = L
        self.R = R

class SegmentTree:
    
    def __init__(self, nums: List[int]):
        self.root = self.build_tree(nums, 0, len(nums)-1)

    def build_tree(self, nums, L, R):
        if L == R:
            return SegmentTreeNode(nums[L], L, R)
        
        root = SegmentTreeNode(0, L, R)
        M = (L + R) // 2
        root.left = self.build_tree(nums, L, M)
        root.right = self.build_tree(nums, M+1, R)
        root.range_sum = root.left.range_sum + root.right.range_sum
        return root

    def update(self, index: int, val: int) -> None:
        def update_tree(node, index, val):
            L, R = node.L, node.R
            if L == R:
                node.range_sum = val
                return
            M = (L + R) // 2
            if index <= M:
                update_tree(node.left, index, val)
            else:
                update_tree(node.right, index, val)
            node.range_sum = node.left.range_sum + node.right.range_sum
        update_tree(self.root, index, val)

    def query(self, L: int, R: int) -> int:
        def query_range(node, L, R):
            if node.L == L and node.R == R:
                return node.range_sum
            
            M = (node.L + node.R) // 2
            if R <= M:
                return query_range(node.left, L, R)
            elif L > M:
                return query_range(node.right, L, R)
            else:
                return (query_range(node.left, L, M) +
                        query_range(node.right, M+1, R))
        return query_range(self.root, L, R)



