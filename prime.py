
def is_prime(num):
    if num<=1:
        return False
    for i in range(2,num):
        if num%i==0:
            return False
    return True
if __name__ =="__main__":
    num=eval(input("enter a num:"))
    for i in range(0,num+1):
        if is_prime(i):
            print("prime",i)
        else:
            print("not prime",i)