class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_groups = defaultdict(list)

        for word in strs:
            count = [0]*26
            for c in word:
                count[ord(c)-ord('a')] += 1
            anagram_groups[tuple(count)].append(word)
        
        return  list(anagram_groups.values())

    def key(self, w: str)->str:
        return ''.join(sorted(w))