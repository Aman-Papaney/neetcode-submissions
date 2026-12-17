class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        temp = {}

        for i in range(len(strs)):
            sorted_ = ''.join(sorted(strs[i]))

            if sorted_ in temp.keys():
                temp[sorted_].append(strs[i])
            else:
                temp[sorted_] = [strs[i]]

        return (list(temp.values()))