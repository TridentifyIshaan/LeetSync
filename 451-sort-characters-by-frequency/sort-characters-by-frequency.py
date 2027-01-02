class Solution:
    def frequencySort(self, s: str) -> str:
        result = ""
        dict = {}
        for ch in s:
            dict[ch] = dict.get(ch,0) + 1
        sorted_ch = sorted(dict.items(), key = lambda x : x[1], reverse=True)
        for ch, freq in sorted_ch:
            result += ch * freq
        return result