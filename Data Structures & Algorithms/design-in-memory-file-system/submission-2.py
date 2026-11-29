class FileSystem:

    def __init__(self):
        self.root = dict()

    def ls(self, path: str) -> List[str]:
        if path == "/":
            return sorted(self.root.keys())
        curr = self.root
        j = 1
        for i in range(1, len(path)):
            if path[i] == "/":
                curr = curr[path[j:i]]
                j = i + 1
        curr = curr[d := path[j:]]
        return sorted(curr.keys()) if type(curr) is dict else [d]

    def mkdir(self, path: str) -> None:
        if path == "/":
            return
        curr = self.root
        j = 1
        for i in range(1, len(path)):
            if path[i] == "/":
                if (t := curr.get(d := path[j:i])) is None:
                    curr[d] = curr = dict()
                else:
                    curr = t
                j = i + 1
        if curr.get(d := path[j:]) is None:
            curr[d] = dict()

    def addContentToFile(self, filePath: str, content: str) -> None:
        curr = self.root
        j = 1
        for i in range(1, len(filePath)):
            if filePath[i] == "/":
                curr = curr[filePath[j:i]]
                j = i + 1
        curr[d] = curr.get(d := filePath[j:], "") + content

    def readContentFromFile(self, filePath: str) -> str:
        curr = self.root
        j = 1
        for i in range(1, len(filePath)):
            if filePath[i] == "/":
                curr = curr[filePath[j:i]]
                j = i + 1
        return curr[filePath[j:]]


# Your FileSystem object will be instantiated and called as such:
# obj = FileSystem()
# param_1 = obj.ls(path)
# obj.mkdir(path)
# obj.addContentToFile(filePath,content)
# param_4 = obj.readContentFromFile(filePath)
