# 1. Second-largest unique element without sort() or max()
def second_largest(arr):
    largest = second = None
    for num in arr:
        if largest is None or num > largest:
            if num != largest:
                second = largest
            largest = num
        elif num != largest and (second is None or num > second):
            second = num
    return second

print("1.", second_largest([10, 20, 20, 8, 15]))  # 15


# 2. All pairs whose sum equals a target
def pairs_with_sum(arr, target):
    seen = set()
    pairs = set()
    for num in arr:
        other = target - num
        if other in seen:
            pairs.add((min(num, other), max(num, other)))
        seen.add(num)
    return list(pairs)

print("2.", pairs_with_sum([2, 4, 3, 5, 7, 8, 1], 9))


# 3. Move zeros to the end, preserving order
def move_zeros(arr):
    result = [num for num in arr if num != 0]
    result.extend([0] * (len(arr) - len(result)))
    return result

print("3.", move_zeros([0, 1, 0, 3, 12]))  # [1, 3, 12, 0, 0]


# 4. Find missing number from 1 to N
def missing_number(arr, n):
    expected = n * (n + 1) // 2
    return expected - sum(arr)

print("4.", missing_number([1, 2, 4, 5], 5))  # 3


# 5. Find duplicate elements without nested loops
def find_duplicates(arr):
    seen = set()
    duplicates = set()
    for num in arr:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)
    return list(duplicates)

print("5.", find_duplicates([1, 2, 3, 2, 4, 1, 5]))


# 6. First non-repeating character
def first_non_repeating(text):
    counts = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
    for char in text:
        if counts[char] == 1:
            return char
    return None

print("6.", first_non_repeating("swiss"))  # w


# 7. Check anagrams without sorted()
def are_anagrams(a, b):
    if len(a) != len(b):
        return False
    counts = {}
    for char in a:
        counts[char] = counts.get(char, 0) + 1
    for char in b:
        if char not in counts:
            return False
        counts[char] -= 1
        if counts[char] < 0:
            return False
    return True

print("7.", are_anagrams("listen", "silent"))  # True


# 8. Merge two sorted arrays without sort()
def merge_sorted(a, b):
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result

print("8.", merge_sorted([1, 3, 5], [2, 4, 6]))


# 9. Rotate an array right by K positions
def rotate_right(arr, k):
    if not arr:
        return []
    k %= len(arr)
    return arr[-k:] + arr[:-k] if k else arr[:]

print("9.", rotate_right([1, 2, 3, 4, 5], 2))


# 10. Intersection including duplicate occurrences
def intersection_with_duplicates(a, b):
    counts = {}
    for num in a:
        counts[num] = counts.get(num, 0) + 1
    result = []
    for num in b:
        if counts.get(num, 0) > 0:
            result.append(num)
            counts[num] -= 1
    return result

print("10.", intersection_with_duplicates([1, 2, 2, 3], [2, 2, 2, 3]))


# 11. Maximum sum of a contiguous subarray (Kadane's algorithm)
def max_subarray_sum(arr):
    if not arr:
        raise ValueError("Array must not be empty")
    current = best = arr[0]
    for num in arr[1:]:
        current = max(num, current + num)
        best = max(best, current)
    return best

print("11.", max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6


# 12. Longest substring without repeating characters
def longest_unique_substring(text):
    last_seen = {}
    start = 0
    best_length = 0
    best_text = ""
    for end, char in enumerate(text):
        if char in last_seen and last_seen[char] >= start:
            start = last_seen[char] + 1
        last_seen[char] = end
        if end - start + 1 > best_length:
            best_length = end - start + 1
            best_text = text[start:end + 1]
    return best_text

print("12.", longest_unique_substring("abcabcbb"))  # abc


# 13. Longest common prefix
def longest_common_prefix(words):
    if not words:
        return ""
    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix

print("13.", longest_common_prefix(["flower", "flow", "flight"]))  # fl


# 14. Group strings into anagram groups
def group_anagrams(words):
    groups = {}
    for word in words:
        key = tuple(sorted(word))
        groups.setdefault(key, []).append(word)
    return list(groups.values())

print("14.", group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))


# 15. Kth largest element in an unsorted array (distinct positions)
def kth_largest(arr, k):
    if k < 1 or k > len(arr):
        raise ValueError("k is outside the array length")
    values = list(arr)
    for i in range(k):
        largest_index = i
        for j in range(i + 1, len(values)):
            if values[j] > values[largest_index]:
                largest_index = j
        values[i], values[largest_index] = values[largest_index], values[i]
    return values[k - 1]

print("15.", kth_largest([3, 2, 1, 5, 6, 4], 2))  # 5


# 16. Balanced parentheses using a stack
def balanced_parentheses(text):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
    return len(stack) == 0

print("16.", balanced_parentheses("{[()]}"))  # True


# 17. Find all subarrays whose sum equals target
def subarrays_with_sum(arr, target):
    result = []
    for start in range(len(arr)):
        total = 0
        for end in range(start, len(arr)):
            total += arr[end]
            if total == target:
                result.append(arr[start:end + 1])
    return result

print("17.", subarrays_with_sum([1, 2, 3, -2, 5], 5))


# 18. Merge overlapping intervals
def merge_intervals(intervals):
    if not intervals:
        return []
    intervals = sorted(intervals, key=lambda item: item[0])
    merged = [list(intervals[0])]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged

print("18.", merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))


# 19. Search in a rotated sorted array; returns index or -1
def search_rotated(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        if arr[left] <= arr[mid]:
            if arr[left] <= target < arr[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if arr[mid] < target <= arr[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1

print("19.", search_rotated([4, 5, 6, 7, 0, 1, 2], 0))  # 4


# 20. Longest consecutive sequence in an unsorted array
def longest_consecutive(arr):
    values = set(arr)
    best = 0
    for num in values:
        if num - 1 not in values:
            length = 1
            while num + length in values:
                length += 1
            best = max(best, length)
    return best

print("20.", longest_consecutive([100, 4, 200, 1, 3, 2]))  # 4


# 21. Trapping rainwater (two pointers)
def trapped_rainwater(height):
    left, right = 0, len(height) - 1
    left_max = right_max = water = 0
    while left < right:
        if height[left] <= height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water

print("21.", trapped_rainwater([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))  # 6


# 22. Median of two sorted arrays in O(log(min(m,n)))
def median_two_sorted(a, b):
    if len(a) > len(b):
        a, b = b, a
    m, n = len(a), len(b)
    if n == 0:
        raise ValueError("Both arrays are empty")
    low, high = 0, m
    half = (m + n + 1) // 2
    while low <= high:
        i = (low + high) // 2
        j = half - i
        left_a = float("-inf") if i == 0 else a[i - 1]
        right_a = float("inf") if i == m else a[i]
        left_b = float("-inf") if j == 0 else b[j - 1]
        right_b = float("inf") if j == n else b[j]
        if left_a <= right_b and left_b <= right_a:
            if (m + n) % 2:
                return max(left_a, left_b)
            return (max(left_a, left_b) + min(right_a, right_b)) / 2
        if left_a > right_b:
            high = i - 1
        else:
            low = i + 1
    raise ValueError("Input arrays must be sorted")

print("22.", median_two_sorted([1, 3], [2]))  # 2


# 23. Maximum product of a contiguous subarray
def max_product_subarray(arr):
    if not arr:
        raise ValueError("Array must not be empty")
    current_max = current_min = answer = arr[0]
    for num in arr[1:]:
        if num < 0:
            current_max, current_min = current_min, current_max
        current_max = max(num, current_max * num)
        current_min = min(num, current_min * num)
        answer = max(answer, current_max)
    return answer

print("23.", max_product_subarray([2, 3, -2, 4]))  # 6


# 24. Smallest missing positive integer
def first_missing_positive(arr):
    values = set(arr)
    number = 1
    while number in values:
        number += 1
    return number

print("24.", first_missing_positive([3, 4, -1, 1]))  # 2


# 25. Count subarrays whose sum equals K
def count_subarrays_sum_k(arr, k):
    counts = {0: 1}
    total = answer = 0
    for num in arr:
        total += num
        answer += counts.get(total - k, 0)
        counts[total] = counts.get(total, 0) + 1
    return answer

print("25.", count_subarrays_sum_k([1, 1, 1], 2))  # 2


# 26. Longest increasing subsequence (returns one LIS)
def longest_increasing_subsequence(arr):
    if not arr:
        return []
    tails = []
    tail_indices = []
    previous = [-1] * len(arr)
    for i, num in enumerate(arr):
        left, right = 0, len(tails)
        while left < right:
            mid = (left + right) // 2
            if tails[mid] < num:
                left = mid + 1
            else:
                right = mid
        pos = left
        if pos > 0:
            previous[i] = tail_indices[pos - 1]
        if pos == len(tails):
            tails.append(num)
            tail_indices.append(i)
        else:
            tails[pos] = num
            tail_indices[pos] = i
    result = []
    index = tail_indices[-1]
    while index != -1:
        result.append(arr[index])
        index = previous[index]
    return result[::-1]

print("26.", longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]))


# 27. Coin Change – minimum number of coins (unlimited coins)
def coin_change(coins, amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value:
                dp[value] = min(dp[value], dp[value - coin] + 1)
    return -1 if dp[amount] == float("inf") else dp[amount]

print("27.", coin_change([1, 2, 5], 11))  # 3


# 28. Word Break – can the string be segmented using dictionary words?
def word_break(text, word_list):
    words = set(word_list)
    dp = [False] * (len(text) + 1)
    dp[0] = True
    for end in range(1, len(text) + 1):
        for start in range(end):
            if dp[start] and text[start:end] in words:
                dp[end] = True
                break
    return dp[-1]

print("28.", word_break("leetcode", ["leet", "code"]))  # True


# 29. Minimum jumps to reach the last index
def minimum_jumps(arr):
    n = len(arr)
    if n <= 1:
        return 0
    jumps = current_end = farthest = 0
    for i in range(n - 1):
        if i > farthest:
            return -1
        farthest = max(farthest, i + arr[i])
        if i == current_end:
            if farthest == current_end:
                return -1
            jumps += 1
            current_end = farthest
            if current_end >= n - 1:
                return jumps
    return -1

print("29.", minimum_jumps([2, 3, 1, 1, 4]))  # 2


# 30. Maximum stock profit with multiple transactions
def max_stock_profit(prices):
    profit = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            profit += prices[i] - prices[i - 1]
    return profit

print("30.", max_stock_profit([7, 1, 5, 3, 6, 4]))  # 7


# 31. LRU Cache with O(1) get() and put()
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if self.capacity <= 0:
            return
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

cache = LRUCache(2)
cache.put(1, 10)
cache.put(2, 20)
print("31.", cache.get(1))  # 10
cache.put(3, 30)
print("31.", cache.get(2))  # -1


# 32. Min Stack with O(1) operations
class MinStack:
    def __init__(self):
        self.stack = []
        self.minimums = []

    def push(self, value):
        self.stack.append(value)
        if not self.minimums or value <= self.minimums[-1]:
            self.minimums.append(value)

    def pop(self):
        if not self.stack:
            raise IndexError("pop from empty stack")
        value = self.stack.pop()
        if value == self.minimums[-1]:
            self.minimums.pop()
        return value

    def top(self):
        if not self.stack:
            raise IndexError("stack is empty")
        return self.stack[-1]

    def getMin(self):
        if not self.minimums:
            raise IndexError("stack is empty")
        return self.minimums[-1]

stack = MinStack()
stack.push(5)
stack.push(2)
stack.push(8)
print("32.", stack.getMin())  # 2


# 33. Number of islands using DFS (1 = land, 0 = water)
def number_of_islands(grid):
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited = set()

    def dfs(r, c):
        if (r < 0 or r >= rows or c < 0 or c >= cols
                or grid[r][c] != 1 or (r, c) in visited):
            return
        visited.add((r, c))
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and (r, c) not in visited:
                count += 1
                dfs(r, c)
    return count

print("33.", number_of_islands([
    [1, 1, 0, 0],
    [1, 0, 0, 1],
    [0, 0, 1, 1]
]))  # 2


# 34. Dijkstra's shortest path for a weighted graph (non-negative weights)
import heapq

def dijkstra(graph, start):
    distances = {node: float("inf") for node in graph}
    distances[start] = 0
    heap = [(0, start)]
    while heap:
        distance, node = heapq.heappop(heap)
        if distance != distances[node]:
            continue
        for neighbor, weight in graph[node]:
            if weight < 0:
                raise ValueError("Dijkstra does not support negative weights")
            new_distance = distance + weight
            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                heapq.heappush(heap, (new_distance, neighbor))
    return distances

graph = {
    "A": [("B", 4), ("C", 1)],
    "B": [("D", 1)],
    "C": [("B", 2), ("D", 5)],
    "D": []
}
print("34.", dijkstra(graph, "A"))


# 35. Detect cycle in directed and undirected graphs
def has_cycle_undirected(graph):
    visited = set()

    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False

    for node in graph:
        if node not in visited and dfs(node, None):
            return True
    return False


def has_cycle_directed(graph):
    # 0 = not visited, 1 = currently visiting, 2 = finished
    state = {node: 0 for node in graph}

    def dfs(node):
        state[node] = 1
        for neighbor in graph[node]:
            if state.get(neighbor, 0) == 1:
                return True
            if state.get(neighbor, 0) == 0 and dfs(neighbor):
                return True
        state[node] = 2
        return False

    for node in graph:
        if state[node] == 0 and dfs(node):
            return True
    return False

print("35 undirected.", has_cycle_undirected({0: [1, 2], 1: [0, 2], 2: [0, 1]}))
print("35 directed.", has_cycle_directed({0: [1], 1: [2], 2: [0]}))


# 36. Topological sorting using Kahn's algorithm
def topological_sort(graph):
    indegree = {node: 0 for node in graph}
    for node in graph:
        for neighbor in graph[node]:
            indegree.setdefault(neighbor, 0)
            indegree[neighbor] += 1
    queue = [node for node in indegree if indegree[node] == 0]
    order = []
    index = 0
    while index < len(queue):
        node = queue[index]
        index += 1
        order.append(node)
        for neighbor in graph.get(node, []):
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    if len(order) != len(indegree):
        raise ValueError("Graph contains a cycle")
    return order

print("36.", topological_sort({0: [1, 2], 1: [3], 2: [3], 3: []}))


# 37. N-Queens using backtracking (returns board arrangements)
def solve_n_queens(n):
    results = []
    board = [-1] * n
    columns = set()
    diag1 = set()  # row - column
    diag2 = set()  # row + column

    def backtrack(row):
        if row == n:
            results.append([
                "." * col + "Q" + "." * (n - col - 1)
                for col in board
            ])
            return
        for col in range(n):
            if col in columns or row - col in diag1 or row + col in diag2:
                continue
            board[row] = col
            columns.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            backtrack(row + 1)
            columns.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)
            board[row] = -1

    backtrack(0)
    return results

print("37.", len(solve_n_queens(4)), "solutions for 4 queens")  # 2


# 38. All unique permutations of a string or array
def unique_permutations(items):
    items = list(items)
    items.sort()
    result = []
    used = [False] * len(items)
    current = []

    def backtrack():
        if len(current) == len(items):
            result.append(current.copy())
            return
        for i in range(len(items)):
            if used[i]:
                continue
            if i > 0 and items[i] == items[i - 1] and not used[i - 1]:
                continue
            used[i] = True
            current.append(items[i])
            backtrack()
            current.pop()
            used[i] = False

    backtrack()
    return result

print("38.", unique_permutations("AAB"))


# 39. Serialize and deserialize a binary tree using level order
class TreeNode:
    def __init__(self, value):
        self.val = value
        self.left = None
        self.right = None


def serialize(root):
    if root is None:
        return "[]"
    values = []
    queue = [root]
    index = 0
    while index < len(queue):
        node = queue[index]
        index += 1
        if node is None:
            values.append("null")
        else:
            values.append(str(node.val))
            queue.append(node.left)
            queue.append(node.right)
    while values and values[-1] == "null":
        values.pop()
    return "[" + ",".join(values) + "]"


def deserialize(data):
    content = data.strip()[1:-1].strip()
    if not content:
        return None
    values = [item.strip() for item in content.split(",")]
    if values[0] == "null":
        return None
    root = TreeNode(int(values[0]))
    queue = [root]
    index = 1
    parent_index = 0
    while parent_index < len(queue) and index < len(values):
        parent = queue[parent_index]
        parent_index += 1
        if index < len(values) and values[index] != "null":
            parent.left = TreeNode(int(values[index]))
            queue.append(parent.left)
        index += 1
        if index < len(values) and values[index] != "null":
            parent.right = TreeNode(int(values[index]))
            queue.append(parent.right)
        index += 1
    return root

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.right.left = TreeNode(4)
encoded = serialize(root)
print("39.", encoded, "->", serialize(deserialize(encoded)))


# 40. Lowest Common Ancestor in a binary tree
def lowest_common_ancestor(root, p, q):
    if root is None or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left is not None and right is not None:
        return root
    return left if left is not None else right

