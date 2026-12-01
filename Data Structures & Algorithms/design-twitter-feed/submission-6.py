class Twitter:

    def __init__(self):
        # what variables are necessary
        self.count = 0
        self.tweetMap = defaultdict(list)  # userId -> list of [count, tweetIds]
        self.followMap = defaultdict(set)  # userId -> set of followeeId

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append([-self.count, tweetId])
        self.count += 1 

    def getNewsFeed(self, userId: int) -> List[int]:
        feed, heap = [], []

        # add all of the following + user tweets to a heap
        self.followMap[userId].add(userId)
        for followeeId in self.followMap[userId]:
            if self.tweetMap[followeeId]:
                index = len(self.tweetMap[followeeId]) - 1
                count, tweetId = self.tweetMap[followeeId][index]
                heapq.heappush(heap, (count, tweetId, followeeId, index))
        
        # now, we have a heap containing all of the user + following tweets, so we remove from the heap based upon the largest count (most recent)
        while len(feed) < 10 and heap:
            count, tweetId, followeeId, index = heapq.heappop(heap)
            feed.append(tweetId)

            if index > 0: # if the index correspons to a value
                count, tweetId = self.tweetMap[followeeId][index - 1]
                heapq.heappush(heap, (count, tweetId, followeeId, index - 1))

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].discard(followeeId)