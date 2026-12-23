class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        locs = path.split("/")
        for addr in locs:
            if addr == "" or addr == ".":
                continue
            elif addr == "..":
                if stack:
                    stack.pop()
            else:
                stack.append(addr)
        return "/" + "/".join(stack)