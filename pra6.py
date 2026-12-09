class VoteException(Exception):
    def __init__(self):
        print("Cannot Vote")

try:
    vote=19
    if(vote>19):
        print("Vote Accepted")
    else:
        raise VoteException()
except(Exception):
    print("less then 19")
