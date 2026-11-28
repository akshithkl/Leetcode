from collections import deque

def ladderLength(beginWord, endWord, wordList):
    
    wordSet = set(wordList)
    
    if endWord not in wordSet:
        return 0

    queue = deque([(beginWord, 1)])  # (word, steps)

    while queue:
        word, level = queue.popleft()

        if word == endWord:
            return level

        # try changing every letter
        for i in range(len(word)):
            for ch in 'abcdefghijklmnopqrstuvwxyz':

                new_word = word[:i] + ch + word[i+1:]

                if new_word in wordSet:
                    queue.append((new_word, level + 1))
                    wordSet.remove(new_word)  # mark visited

    return 0

    
beginWord = "hit"
endWord = "cog"
wordList = ["hot","dot","dog","lot","log","cog"]

print(ladderLength(beginWord, endWord, wordList))  # Output: 5


# | Aspect               | Value                                                                                                                                                  |
# | -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
# | **Problem Type**     | Graph, Shortest Path                                                                                                                                   |
# | **Array Type**       | String Array (Word List)                                                                                                                               |
# | **Algorithm**        | Breadth-First Search (BFS)                                                                                                                             |
# | **Approach**         | Treat each word as a graph node. Generate all possible one-letter transformations and use BFS to find the shortest path from `beginWord` to `endWord`. |
# | **Technique**        | Graph Modeling, Queue, Hash Set (Visited), String Transformation                                                                                       |
# | **Time Complexity**  | **O(N × L × 26)** ≈ **O(N × L)**, where `N` = number of words, `L` = length of each word                                                               |
# | **Space Complexity** | **O(N)**                                                                                                                                               |
