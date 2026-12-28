"""Day 22: Trie (prefix tree).

Insert, exact search, prefix search, and wildcard search where "."
matches any single character. Words sharing a prefix share the path,
so lookup cost depends on word length, not on how many words are stored.
"""


class TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def _walk(self, prefix):
        node = self.root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._walk(prefix) is not None

    def words_with_prefix(self, prefix):
        node = self._walk(prefix)
        if node is None:
            return []
        found = []

        def dfs(node, path):
            if node.is_end:
                found.append(prefix + "".join(path))
            for ch in sorted(node.children):
                path.append(ch)
                dfs(node.children[ch], path)
                path.pop()

        dfs(node, [])
        return found

    def search_wildcard(self, pattern):
        def dfs(node, i):
            if i == len(pattern):
                return node.is_end
            ch = pattern[i]
            if ch == ".":
                return any(dfs(child, i + 1) for child in node.children.values())
            child = node.children.get(ch)
            return child is not None and dfs(child, i + 1)

        return dfs(self.root, 0)


if __name__ == "__main__":
    trie = Trie()
    for word in ["apple", "app", "application", "apply", "banana", "band"]:
        trie.insert(word)

    assert trie.search("app")
    assert trie.search("apple")
    assert not trie.search("appl")
    assert not trie.search("apples")
    assert not trie.search("ban")

    assert trie.starts_with("appl")
    assert trie.starts_with("ban")
    assert not trie.starts_with("cat")

    assert trie.words_with_prefix("app") == ["app", "apple", "application", "apply"]
    assert trie.words_with_prefix("ban") == ["banana", "band"]
    assert trie.words_with_prefix("z") == []

    assert trie.search_wildcard("a.p")
    assert trie.search_wildcard("ban..a")
    assert trie.search_wildcard("ban.")
    assert not trie.search_wildcard("ba.")
    assert trie.search_wildcard(".....")
    assert not trie.search_wildcard(".......")

    empty = Trie()
    assert not empty.search("a")
    assert empty.words_with_prefix("") == []

    print("All trie checks passed.")
    print('words_with_prefix("app") =', trie.words_with_prefix("app"))
