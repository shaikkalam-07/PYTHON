def average(n):
    return sum(n)/len(n)
num=list(map(int,input().split()))
avg=average(num)
print("average of the number is:",avg)