import os

source = os.open("source.txt", os.O_RDONLY)
destination = os.open("destination.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)

while True:
    data = os.read(source, 1024)

    if not data:
        break

    os.write(destination, data)

os.close(source)
os.close(destination)

print("File copied successfully!")
