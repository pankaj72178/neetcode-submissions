class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        d = Counter(tasks)

        max_freq = max(d.values())
        count_max = 0

        for i in d:
            if d[i] == max_freq:
                count_max += 1

        return max(len(tasks), (max_freq - 1) * (n + 1) + count_max)