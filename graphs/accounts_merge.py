"""
Problem: Accounts Merge
Each account is a list whose first element is a person's name and
whose remaining elements are that account's email addresses. Two
accounts belong to the same person if they share any email. Merge
all accounts belonging to the same person and return, per person,
the name followed by their emails sorted in ascending order. The
merged accounts may be returned in any order.
Example: [["John","johnsmith@mail.com","john_newyork@mail.com"],
          ["John","johnsmith@mail.com","john00@mail.com"],
          ["Mary","mary@mail.com"],
          ["John","johnnybravo@mail.com"]]
      -> [["John","john00@mail.com","john_newyork@mail.com","johnsmith@mail.com"],
          ["Mary","mary@mail.com"],
          ["John","johnnybravo@mail.com"]]

Approach: Union-Find over account indices. Map each email to the
first account that owns it; every later account showing the same
email is unioned with that first owner, which transitively merges
chains of accounts linked by different shared emails. Then group
emails by their account's root, attach the root account's name
(every account in a component shares the name), sort each group's
emails, and sort the merged accounts for a deterministic result.

Time Complexity: O(n * k * alpha(n) + E log E), n accounts of up to
    k emails each and E distinct emails overall (sorting dominates)
Space Complexity: O(E + n)
"""

from __future__ import annotations


class UnionFind:
    """Disjoint set union with path compression and union by rank."""

    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:  # path halving
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x: int, y: int) -> bool:
        """Join the sets of x and y. Return False if already joined."""
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True


def accounts_merge(accounts: list[list[str]]) -> list[list[str]]:
    """Merge accounts that share an email; return each merged
    account as [name, *emails sorted ascending], with the accounts
    themselves sorted for determinism."""
    uf = UnionFind(len(accounts))
    first_owner: dict[str, int] = {}
    for index, account in enumerate(accounts):
        for email in account[1:]:
            if email in first_owner:
                uf.union(index, first_owner[email])
            else:
                first_owner[email] = index

    emails_by_root: dict[int, set[str]] = {}
    for index, account in enumerate(accounts):
        root = uf.find(index)
        emails_by_root.setdefault(root, set()).update(account[1:])

    merged = [
        [accounts[root][0], *sorted(emails)]
        for root, emails in emails_by_root.items()
    ]
    merged.sort(key=lambda account: (account[0], account[1:]))
    return merged


if __name__ == "__main__":
    assert accounts_merge(
        [
            ["John", "johnsmith@mail.com", "john_newyork@mail.com"],
            ["John", "johnsmith@mail.com", "john00@mail.com"],
            ["Mary", "mary@mail.com"],
            ["John", "johnnybravo@mail.com"],
        ]
    ) == [
        ["John", "john00@mail.com", "john_newyork@mail.com", "johnsmith@mail.com"],
        ["John", "johnnybravo@mail.com"],
        ["Mary", "mary@mail.com"],
    ]
    # Edge cases: no accounts, a single account, an account with no emails
    assert accounts_merge([]) == []
    assert accounts_merge([["Alex", "alex@mail.com"]]) == [["Alex", "alex@mail.com"]]
    assert accounts_merge([["Alex"]]) == [["Alex"]]
    print("accounts_merge: OK")
