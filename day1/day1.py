from collections import defaultdict

f=[int(x) for x in open("day1.txt",'r').read().splitlines()]
count = defaultdict(int)
for i in f:
    count[i]+=1
flopped=[]
for i,j in count.items():
    flopped.append([j,i])
flopped.sort(reverse=True)
print("pt1 ", flopped[0][1]*flopped[1][1]*flopped[2][1])
print("pt2 ", flopped[len(flopped)-1][1]*flopped[len(flopped)-2][1]*flopped[len(flopped)-3][1])