class Node:
    def __init__(self,url='',prev=None,next=None):
        self.url = url
        self.prev = prev
        self.next = next

class BrowserHistory:

    def __init__(self, homepage: str):
        self.curNode = Node(url=homepage)        

    def visit(self, url: str) -> None:
        self.curNode.next = Node(url=url)
        self.curNode.next.prev = self.curNode
        self.curNode = self.curNode.next

    def back(self, steps: int) -> str:
        while self.curNode.prev and steps > 0:
            self.curNode = self.curNode.prev
            steps -= 1
        return self.curNode.url
      
    def forward(self, steps: int) -> str:
        while self.curNode.next and steps > 0:
            self.curNode = self.curNode.next
            steps -= 1
        return self.curNode.url

        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)