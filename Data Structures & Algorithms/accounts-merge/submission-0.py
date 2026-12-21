from collections import defaultdict

class UnionFind:
    def __init__(self, n):
        self.parents = list(range(n))
        self.ranks = [0] * n
    
    def find(self, x):
        while x != self.parents[x]:
            self.parents[x] = self.parents[self.parents[x]]
            x = self.parents[x]
        return x
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        
        if self.ranks[px] > self.ranks[py]:
            self.parents[py] = px
        elif self.ranks[px] < self.ranks[py]:
            self.parents[px] = py
        else:
            self.parents[px] = py
            self.ranks[py] += 1
        return True

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = UnionFind(len(accounts))
        email_to_account = {}
        for i, names in enumerate(accounts):
            for email in names[1:]:
                if email not in email_to_account:
                    email_to_account[email] = i
                else:
                    uf.union(i, email_to_account[email])
        merged_accounts = defaultdict(list)
        for email, i in email_to_account.items():
            parent_i = uf.find(i)
            merged_accounts[parent_i].append(email)

        result = []        
        for i, emails in merged_accounts.items():
            name = accounts[i][0]
            result.append([name] + sorted(merged_accounts[i]))
        return result

    

        