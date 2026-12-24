import os

pid = os.fork()

if pid == 0:
    print("Child Process Started")
    print("Child Process ID:", os.getpid())
    os._exit(0)

else:
    print("Parent Process Waiting...")
    os.wait()
    print("Child Process Completed")
