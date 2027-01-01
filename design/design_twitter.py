"""
Problem: Design Twitter
Design a simplified Twitter: users post tweets, follow/unfollow other
users, and retrieve the 10 most recent tweet ids in their news feed
(their own tweets plus those of everyone they follow, newest first).

Example: post(1, 5); feed(1) -> [5]
         follow(1, 2); post(2, 6); feed(1) -> [6, 5]
         unfollow(1, 2); feed(1) -> [5]

Approach: A global monotonically increasing timestamp stamps every
tweet, so recency is a total order. Each user's tweets are kept in a
list in posting order. get_news_feed runs a k-way merge over the
per-user lists (self + followees) with a max-heap seeded with each
list's newest tweet: pop the newest, push that author's next-older
tweet, stop after 10. This avoids sorting every tweet ever posted.

Time Complexity: O(1) post/follow/unfollow; O((10 + f) log f) feed,
                 where f is the number of followed users
Space Complexity: O(total tweets + total follows)
"""

from __future__ import annotations

import heapq
from collections import defaultdict


class Twitter:
    """Simplified Twitter with follow graph and merged news feed."""

    def __init__(self) -> None:
        self._time = 0
        self._tweets: dict[int, list[tuple[int, int]]] = defaultdict(list)
        self._follows: dict[int, set[int]] = defaultdict(set)

    def post_tweet(self, user_id: int, tweet_id: int) -> None:
        """Post a tweet; later posts are always newer than earlier ones."""
        self._time += 1
        self._tweets[user_id].append((self._time, tweet_id))

    def follow(self, follower_id: int, followee_id: int) -> None:
        """Follow another user (self-follows and duplicates are no-ops)."""
        if follower_id != followee_id:
            self._follows[follower_id].add(followee_id)

    def unfollow(self, follower_id: int, followee_id: int) -> None:
        """Stop following a user; unfollowing a non-followee is a no-op."""
        self._follows[follower_id].discard(followee_id)

    def get_news_feed(self, user_id: int) -> list[int]:
        """Return the 10 most recent tweet ids from self + followees."""
        authors = {user_id} | self._follows[user_id]
        heap: list[tuple[int, int, int]] = []  # (-time, author, index)
        for author in authors:
            tweets = self._tweets[author]
            if tweets:
                heapq.heappush(heap, (-tweets[-1][0], author, len(tweets) - 1))
        feed: list[int] = []
        while heap and len(feed) < 10:
            _, author, idx = heapq.heappop(heap)
            feed.append(self._tweets[author][idx][1])
            if idx > 0:
                prev = self._tweets[author][idx - 1]
                heapq.heappush(heap, (-prev[0], author, idx - 1))
        return feed


if __name__ == "__main__":
    twitter = Twitter()
    twitter.post_tweet(1, 5)
    assert twitter.get_news_feed(1) == [5]
    twitter.follow(1, 2)
    twitter.post_tweet(2, 6)
    assert twitter.get_news_feed(1) == [6, 5]
    twitter.unfollow(1, 2)
    assert twitter.get_news_feed(1) == [5]
    # Edge cases: unknown user, self-follow, feed capped at 10
    assert twitter.get_news_feed(99) == []
    twitter.follow(1, 1)
    assert twitter.get_news_feed(1) == [5]
    for tweet_id in range(100, 115):
        twitter.post_tweet(3, tweet_id)
    assert twitter.get_news_feed(3) == list(range(114, 104, -1))
    print("design_twitter: OK")
