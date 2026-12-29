class Solution:
    def numPairsDivisibleBy60(self, time: list[int]) -> int:
        freq = defaultdict(int)
        pairs = 0
        for i in range(len(time)):
            if (60 - time[i] % 60) % 60 in freq:
                pairs += freq[(60 - time[i] % 60) % 60]
            freq[time[i]% 60] += 1
        return pairs
        