##try:
##    print(8/10)
##except Exception:
##    print("error")
##else:
##    print("Hello")
##finally:
##    print("Code Executed")

class VoteException(Exception):
    def __init__(self):
        print("According to Section 234...")

age=int(input("Enter Age: "))
try:
    if(age>18):
        print("Can Vote")
    else:
        raise VoteException
except VoteException:
    print("No voting rights")
finally:
    print("Completed")
