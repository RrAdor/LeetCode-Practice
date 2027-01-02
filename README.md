# LeetCode Practice

A collection of Python solutions to LeetCode problems.

## Solutions

| Problem | Python file | Approach | Time | Space |
| --- | --- | --- | --- | --- |
| [338. Counting Bits](https://leetcode.com/problems/counting-bits/) | [`Countingbits.py`](Countingbits.py) | Counts set bits for every integer | O(n log n) | O(n) |
| [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | [`ContainerWithMostWater.py`](ContainerWithMostWater.py) | Two pointers | O(n) | O(1) |
| [150. Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | [`lc150.py`](lc150.py) | Stack-based expression evaluation | O(n) | O(n) |
| [394. Decode String](https://leetcode.com/problems/decode-string/) | [`decode_string.py`](decode_string.py) | Stack-based nested string decoding | O(n) | O(n) |
| [933. Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/) | [`number_of_recent_calls.py`](number_of_recent_calls.py) | Sliding-window deque | Amortized O(1) per call | O(n) |
| [1679. Max Number of K-Sum Pairs](https://leetcode.com/problems/max-number-of-k-sum-pairs/) | [`leetcode1679.py`](leetcode1679.py) | Sort and two pointers | O(n log n) | O(n) |
| [443. String Compression](https://leetcode.com/problems/string-compression/) | [`string_compression.py`](string_compression.py) | In-place run-length compression | O(n) | O(1) |
| [649. Dota2 Senate](https://leetcode.com/problems/dota2-senate/) | [`Dota2Senate.py`](Dota2Senate.py) | Queue simulation | O(n) | O(n) |
| [735. Asteroid Collision](https://leetcode.com/problems/asteroid-collision/) | [`asteroid_collision.py`](asteroid_collision.py) | Stack-based collision resolution | O(n) | O(n) |
| [2390. Removing Stars From a String](https://leetcode.com/problems/removing-stars-from-a-string/) | [`removing_stars_from_a_string.py`](removing_stars_from_a_string.py) | Character stack | O(n) | O(n) |
| [1657. Determine if Two Strings Are Close](https://leetcode.com/problems/determine-if-two-strings-are-close/) | [`LC1657.py`](LC1657.py) | Character-frequency comparison | O(n) | O(1) |
| [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | [`MergeTwoSortedLists.py`](MergeTwoSortedLists.py) | Recursive linked-list merge | O(n + m) | O(n + m) |
| [328. Odd Even Linked List](https://leetcode.com/problems/odd-even-linked-list/) | [`OddEvenLinkList.py`](OddEvenLinkList.py) | Separate odd and even-indexed nodes, then connect the lists | O(n) | O(1) |
| [34. Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | [`34.py`](34.py) | Two binary searches with left/right bias | O(log n) | O(1) |
| [67. Add Binary](https://leetcode.com/problems/add-binary/) | [`AddBinary.py`](AddBinary.py) | Convert binary strings to integers, add, and convert back | O(n) | O(n) |
| [258. Add Digits](https://leetcode.com/problems/add-digits/) | [`AddDigits.py`](AddDigits.py) | Repeatedly sum decimal digits until one digit remains | O(log n) | O(log n) |
| [2130. Maximum Twin Sum of a Linked List](https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/) | [`TwinSum.py`](TwinSum.py) | Store node values in a deque and sum matching twins | O(n) | O(n) |

## Problem Details

### Counting Bits

[`Countingbits.py`](Countingbits.py) returns the number of `1` bits in the binary
representation of every integer from `0` to `n`.

```bash
python3 Countingbits.py
# Example output for n = 5: [0, 1, 1, 2, 1, 2]
```

### Container With Most Water

[`ContainerWithMostWater.py`](ContainerWithMostWater.py) solves the Container
With Most Water problem.
The solution uses two pointers. It starts with the widest possible area and
moves the pointer at the shorter line toward the center. This avoids checking
heights that cannot produce a larger area.

```bash
python3 ContainerWithMostWater.py
```

Enter heights separated by spaces:

```text
Enter the heights of the lines separated by spaces: 1 8 6 2 5 4 8 3 7
49
```

### Evaluate Reverse Polish Notation

[`lc150.py`](lc150.py) evaluates an expression in Reverse Polish Notation using
a stack.

```bash
python3 lc150.py
# Enter operators and operands separated by spaces.
```

### Decode String

[`decode_string.py`](decode_string.py) decodes nested forms such as `3[a]2[bc]`.

```bash
python3 decode_string.py
# 3[a]2[bc] -> aaabcbc
```

### Number of Recent Calls

[`number_of_recent_calls.py`](number_of_recent_calls.py) tracks calls made in
the inclusive `3000` millisecond window before the latest ping using a deque.

```python
counter = RecentCounter()
counter.ping(1)
counter.ping(100)
counter.ping(3001)
counter.ping(3002)
```

### Max Number of K-Sum Pairs

[`leetcode1679.py`](leetcode1679.py) uses sorted-array two pointers to count
disjoint pairs that sum to `k`.

```bash
python3 leetcode1679.py
```

### String Compression

[`string_compression.py`](string_compression.py) compresses a character list
in place by replacing consecutive runs with their character and run length.

```bash
python3 string_compression.py
```

### Dota2 Senate

[`Dota2Senate.py`](Dota2Senate.py) simulates Radiant and Dire senate turns.
When a senator acts, they ban the next opposing senator in the queue.

```bash
python3 Dota2Senate.py
# Hard-coded example: RDD -> Radiant
```

### Asteroid Collision

[`asteroid_collision.py`](asteroid_collision.py) uses a stack to determine the
remaining asteroids after left-moving and right-moving asteroids collide.

```bash
python3 asteroid_collision.py
```

### Removing Stars From a String

[`removing_stars_from_a_string.py`](removing_stars_from_a_string.py) removes
each `*` and the closest character to its left.

```bash
python3 removing_stars_from_a_string.py
# leet**cod*e -> lecoe
```

### Determine if Two Strings Are Close

[`LC1657.py`](LC1657.py) compares character sets and sorted frequency
distributions to decide whether two strings are close.

```bash
python3 LC1657.py
```

### Merge Two Sorted Lists

[`MergeTwoSortedLists.py`](MergeTwoSortedLists.py) merges two sorted linked
lists by recursively choosing the smaller head node and returning the remaining
merged list.

```bash
python3 MergeTwoSortedLists.py
# 1 1 2 3 4 4
```

### Odd Even Linked List

[`OddEvenLinkList.py`](OddEvenLinkList.py) maintains separate pointers for odd
and even-positioned nodes, then connects the even-positioned list after the
odd-positioned list.

```bash
python3 OddEvenLinkList.py
# 1 3 2 4
```

### Find First and Last Position of Element in Sorted Array

[`34.py`](34.py) uses two binary searches to find the leftmost and rightmost
positions of `target` in a sorted array.

```python
solution = Solution()
solution.searchRange([5, 7, 7, 8, 8, 10], 8)
# [3, 4]
```

### Add Binary

[`AddBinary.py`](AddBinary.py) converts two binary strings to integers, adds
them, and converts the sum back to binary.

```bash
python3 AddBinary.py
# 11 + 1 -> 100
```

### Add Digits

[`AddDigits.py`](AddDigits.py) repeatedly sums the decimal digits of `num`
until the result has only one digit.

```bash
python3 AddDigits.py
# 38 -> 2
```

### Maximum Twin Sum of a Linked List

[`TwinSum.py`](TwinSum.py) stores all linked-list values in a deque, then
removes values from both ends. Each pair is the sum of a twin pair, and the
largest pair sum is returned.

```bash
python3 TwinSum.py
# 4 2 2 3 -> 7
```
