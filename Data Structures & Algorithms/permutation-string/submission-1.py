class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        size_s1 = len(s1)
        s1_dict = {}
        for k, char in enumerate(s1):
            s1_dict[char] = 1 + s1_dict.get(char, 0)

        s1_temp = set(s1)
        res = False
        for i in range(len(s2) - size_s1 + 1):

            s_temp = {}  
            for j in range(i, i + size_s1):

                char = s2[j] 

                if char not in s1_temp:
                    res = False
                    break

                s_temp[char] = 1 + s_temp.get(char, 0)

                if s_temp[char] > s1_dict[char]:
                    res = False
                    break

                res = True

            if res and len(s_temp) == len(s1_dict):
                return True

        return False