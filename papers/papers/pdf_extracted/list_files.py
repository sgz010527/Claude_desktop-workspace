import os, sys

# Force UTF-8 output
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

path = r'E:\.DBD等离子体二氧化碳加氢转化\1 外文文献'
files = os.listdir(path)
for f in files:
    print(f)