class TreeNode:
    def __init__(self, S, E):
        self.S = S
        self.E = E
        self.left = None
        self.right = None
    
    def __repr__(self):
        return f"({self.S}, {self.E})"

class MyCalendar:
    
    def __init__(self):
        self.root = None

    def book(self, startTime: int, endTime: int) -> bool:
        if not self.root:
            self.root = TreeNode(startTime, endTime)
            return True
        else:
            node = self.root
        while True:
            if startTime >= node.E:
                if node.right is None:
                    node.right = TreeNode(startTime, endTime)
                    break
                else:
                    node = node.right
            elif endTime <= node.S:
                if node.left is None:
                    node.left = TreeNode(startTime, endTime)
                    break
                else:
                    node = node.left
            else:
                return False
        return True
            

# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)