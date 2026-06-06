"""The question enters here
Given an array of strings strs, group all anagrams together into sublists. You may return the output in any order.

An anagram is a string that contains the exact same characters as another string, but the order of the characters can be different.

Example 1:

Input: strs = ["act","pots","tops","cat","stop","hat"]

Output: [["hat"],["act", "cat"],["stop", "pots", "tops"]]
Example 2:

Input: strs = ["x"]

Output: [["x"]]
Example 3:

Input: strs = [""]

Output: [[""]]
Constraints:

1 <= strs.length <= 1000.
0 <= strs[i].length <= 100
strs[i] is made up of lowercase English letters.
"""

#THE SOLUTION GOES BELOW
# LeetCode 49: Group Anagrams
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Create a default dictionary where accessing a missing key
        # automatically initializes it to an empty list.
        # This avoids manual "if key not in dict" checks.
        res = defaultdict(list)

        # Iterate through every string in the input list
        for s in strs:
            # Initialize a count array of 26 zeros, one slot for each letter a-z.
            # This will serve as a "signature" or fingerprint of the string.
            count = [0] * 26

            # Iterate through each character in the current string
            for c in s:
                # ord(c) gets the ASCII value of the character.
                # ord("a") is the ASCII value of 'a'.
                # The difference gives a 0-based index (0 for 'a', 1 for 'b', ..., 25 for 'z').
                # Increment the corresponding slot in the count array.
                count[ord(c) - ord("a")] += 1

            # Lists cannot be used as dictionary keys because they are mutable.
            # Convert the count list to a tuple so it becomes hashable.
            # Anagrams always produce the exact same tuple, so they map to the same key.
            # Append the original (unsorted) string to the list for that signature.
            res[tuple(count)].append(s)

        # Return all the grouped lists of anagrams.
        # res.values() gives a view of all the lists stored in the dictionary.
        return list(res.values())
