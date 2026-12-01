class Solution:
    def frequencySort(self, s: str) -> str:
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch,0)+1

        freq = sorted(freq.items(),key=lambda x :x[1],reverse=True)
        
        result = ""
        for key,val in freq:
            result += str(key)*val
        return result