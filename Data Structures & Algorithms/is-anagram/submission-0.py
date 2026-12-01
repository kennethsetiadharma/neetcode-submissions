class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # initialize empty hash maps
        str1 = {}
        str2 = {}

        # iterate through 1st string and update hashmap to either 1 or increment
        for char in s:
            if char in str1:
                str1[char] += 1
            else:
                str1[char] = 1
        
        # iterate through the 2nd string and update 2nd hashmap
        for char in t:
            if char in str2:
                str2[char] += 1
            else:
                str2[char] = 1
                
        # final check and comparison
        if str1 != str2:
            return False
        return True