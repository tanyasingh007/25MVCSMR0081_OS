#!/bin/bash

mkdir -p backup

count=0

for file in *.txt
do
    if [ -f "$file" ]; then
        cp "$file" backup/
        count=$((count + 1))
    fi
done

echo "Backup completed."
echo "Total files copied: $count"
