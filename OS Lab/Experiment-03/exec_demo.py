import os

print("Before executing another program", flush=True)

os.execlp("ls", "ls", "-l")
