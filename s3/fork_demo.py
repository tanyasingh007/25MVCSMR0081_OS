import os

pid = os.fork()

if pid == 0:
    print("This is the Child Process")
    print("Child Process ID:", os.getpid())
    print("Parent Process ID:", os.getppid())
else:
    print("This is the Parent Process")
    print("Parent Process ID:", os.getpid())
    print("Child Process ID:", pid)
