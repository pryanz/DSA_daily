class Solution:
    def numPairsDivisibleBy60(self, time: list[int]) -> int:
        freq = defaultdict(int)
        pairs = 0
        for t in time:
            r = t % 60
            pairs += freq[(60 - r) % 60]
            freq[r] += 1
        return pairs
        