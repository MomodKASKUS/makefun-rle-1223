import sys,re
s=sys.stdin.buffer.read().strip()
print(re.sub(rb'(.)\1*',lambda m:m.group(1)+str(len(m.group())).encode(),s).decode())
