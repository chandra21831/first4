
num=int(input("enter a num:"))
temp=num
rev=0
while temp > 0:
    d=temp%10
    rev=rev*10+d
    temp//=10
print(rev)
if num==rev:
    print("palindrome")
else:
    print("not a palindrome")