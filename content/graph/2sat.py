"""
 * Author: Emil Lenngren, Simon Lindholm
 * Date: 2011-11-29
 * License: CC0
 * Source: folklore
 * Description: Calculates a valid assignment to boolean variables a, b, c,... to a 2-SAT problem,
 * so that an expression of the type $(a||b)\&\&(!a||c)\&\&(d||!b)\&\&...$
 * becomes true, or reports that it is unsatisfiable.
 * Negated variables are represented by bit-inversions (\texttt{\tilde{}x}).
 * Usage:
 *  ts = TwoSat(number of boolean variables)
 *  ts.either(0, ~3)  # Var 0 is true or var 3 is false
 *  ts.setValue(2)  # Var 2 is true
 *  ts.atMostOne([0,~1,2])  # <= 1 of vars 0, ~1 and 2 are true
 *  ts.solve()  # Returns true iff it is solvable
 *  ts.values[0..N-1] holds the assigned values to the vars
 * Time: O(N+E), where N is the number of boolean variables, and E is the number of clauses.
 * Status: stress-tested
"""

class TwoSat:
    def __init__(self, n=0):
        self.N = n
        self.gr = [[] for _ in range(2 * n)]
        self.values = []  # 0 = false, 1 = true
    
    def addVar(self):  # (optional)
        self.gr.append([])
        self.gr.append([])
        self.N += 1
        return self.N - 1
    
    def either(self, f, j):
        f = max(2 * f, -1 - 2 * f)
        j = max(2 * j, -1 - 2 * j)
        self.gr[f].append(j ^ 1)
        self.gr[j].append(f ^ 1)
    
    def setValue(self, x):
        self.either(x, x)
    
    def atMostOne(self, li):  # (optional)
        if len(li) <= 1:
            return
        cur = ~li[0]
        for i in range(2, len(li)):
            next = self.addVar()
            self.either(cur, ~li[i])
            self.either(cur, next)
            self.either(~li[i], next)
            cur = ~next
        self.either(cur, ~li[1])
    
    def solve(self):
        self.values = [-1] * self.N
        self.val = [0] * (2 * self.N)
        self.comp = [0] * (2 * self.N)
        self.z = []
        self.time = 0
        
        for i in range(2 * self.N):
            if not self.comp[i]:
                self._dfs(i)
        
        for i in range(self.N):
            if self.comp[2 * i] == self.comp[2 * i + 1]:
                return False
        return True
    
    def _dfs(self, i):
        low = self.val[i] = self.time + 1
        self.time += 1
        self.z.append(i)
        for e in self.gr[i]:
            if not self.comp[e]:
                low = min(low, self.val[e] if self.val[e] else self._dfs(e))
        if low == self.val[i]:
            while True:
                x = self.z.pop()
                self.comp[x] = low
                if self.values[x >> 1] == -1:
                    self.values[x >> 1] = x & 1
                if x == i:
                    break
        self.val[i] = low
        return self.val[i]

