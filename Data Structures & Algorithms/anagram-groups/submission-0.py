class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        words = {}
        n = 26
        for string in strs:
            letterFreq = [0] * n
            for char in string:
                letterFreq[ord(char) - ord("a")] += 1

            key = tuple(letterFreq)

            if key not in words:
                words[key] = []
            words[key].append(string)
            
        return list(words.values())