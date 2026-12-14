class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        answer = {}
        for item in strs:
            count = [0] * 26
            for letter in item: 
                count[ord(letter)-97] += 1
            count = tuple(count)
            if count in answer:
                answer[count].append(item)
            else:
                answer[count] = [item]
        return list(answer.values())
            