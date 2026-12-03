class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        max_heap = []

        counts = Counter(tasks)
        # ! max heap

        for task, count in counts.items():
            heapq.heappush(max_heap, (-count, task))

        time = 0
        cooldown = deque()

        # decrement the count, start with the task that will take the longest
        # and then take the other one that doesnt take as long

        # banned or latests?
        # do cooldown and pop them

        while max_heap or cooldown:
            while cooldown and cooldown[0][0] <= time:
                available_time, count, task = cooldown.popleft()
                heapq.heappush(max_heap, (count, task))

            # Execute the most frequent available task.
            if max_heap:
                count, task = heapq.heappop(max_heap)
                count += 1

                if count != 0:
                    available_time = time + n + 1
                    cooldown.append(
                        (available_time, count, task)
                    )
            time += 1                
            
        return time


        