
exec(open('/mnt/files/gtb/wb6.py').read())
import sys
B={'spencer':(43.970,-123.118,44.004,-123.056),'mtrose':(39.300,-119.935,39.352,-119.868)}
for k in sys.argv[1:]:
    print(k,gt6_fetch(k,B[k]),flush=True)
