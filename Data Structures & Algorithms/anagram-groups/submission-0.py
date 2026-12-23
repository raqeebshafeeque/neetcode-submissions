class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_groups = {}

        for word in strs:
            k = self.key(word)
            if k in anagram_groups:
                anagram_groups.get(k, []).append(word)
            else:
                anagram_groups[k] = [word]
        
        return  list(anagram_groups.values())

    def key(self, w: str)->str:
        return ''.join(sorted(w))