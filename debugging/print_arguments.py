#!/usr/bin/python3
import sys

for i in range(1, len(sys.argv)):
    print(sys.argv[i])
sed -i 's/\r$//' print_arguments.py
chmod +x print_arguments.py
git add print_arguments.py
git update-index --chmod=+x print_arguments.py
git commit -m "Fix Python arguments output"
git push
