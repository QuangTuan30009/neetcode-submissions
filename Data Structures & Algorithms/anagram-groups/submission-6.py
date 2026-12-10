class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = defaultdict(list)

        for word in strs:
            sort = sorted(word)
            label = "".join(sort)
            bucket = group[label]
            bucket.append(word)
        result = list(group.values())
        return result




















