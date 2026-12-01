class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        if n == 0:
            return len(tasks)

        counts = Counter(tasks)

        max_heap = [-cnt for cnt in counts.values()]
        heapq.heapify(max_heap)

        cooldown = deque() # [time until available, amount left]

        time = 0

        while cooldown or max_heap:
            time += 1

            if max_heap: # queue of what tasks are available
                remaining = heapq.heappop(max_heap) + 1
                if remaining != 0:
                    cooldown.append([(time + n), remaining])

            if cooldown and cooldown[0][0] == time: # if the cooldown is over add back to available tasks
                time, remaining = cooldown.popleft()
                heapq.heappush(max_heap, remaining)
            
        return time

