f=[list(x) for x in open("day3.txt",'r').read().splitlines()]
pt1=0
pt2=0

for i in range(len(f[0])):
    for j in range(len(f)):
        if f[i][j]=='#':
            for x in range(0,len(f[0])):
                k=1
                while max(i + x, j + k, i + k, i + k + x)<len(f[0]) and min(j - x, j + k - x)>=0:
                    if f[i + x][j + k] == '#' and f[i + k][j - x] == '#' and f[i + k + x][j + k - x] == '#':
                        pt2 += 1
                        if x==0:
                            pt1+=1
                        print("found",i,j,k,x)
                    k += 1
print("part 1: ",pt1, "\n","part 2: ", pt2)
