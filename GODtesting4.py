from threading import *

def threading():
    t1 = Thread(target=st)
    t1.start()


def st():
    while True:
        print("RANDI")



threading()

while True:
    print("RONA")