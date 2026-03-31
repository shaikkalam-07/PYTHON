n=int(input())
temp=n
sum=0
d=len(str(n))
while n!=0:
    rem =n%10
    sum=sum+(rem**d)
    n=n//10
if sum==temp:
          print("armstrong number")
else:
          print("not a armstrong number")