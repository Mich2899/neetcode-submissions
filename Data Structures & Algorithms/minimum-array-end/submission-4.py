# 10011
# res = 0
# n = 4

# x_bin = [1,1,0]
# n_bin = [0,0,1]

# 1. ix = 0, first inside while, ix = 2, x_bin[2]  = 0, [1,1,0], ix = 3, in = 1
# 2. ix = 3, x_bin = [1,1,0,0,1]
class Solution:
    def minEnd(self, n: int, x: int) -> int:
        res = 0
        n-=1

        # create binary representations of x and n-1
        x_bin = [0]*64
        n_bin = [0]*64

        for i in range(0,32):
            x_bin[i] = (x>>i) & 1
            n_bin[i] = (n>>i) & 1

        i_x = 0
        i_n = 0

        while i_x<63:
            while i_x < 63 and x_bin[i_x] != 0:
                i_x += 1
            x_bin[i_x] = n_bin[i_n]
            i_x += 1
            i_n += 1

        i = 0
        while i<63:
            if(x_bin[i] == 1):
                res |= (1<<i)
            i+=1
        
        return res