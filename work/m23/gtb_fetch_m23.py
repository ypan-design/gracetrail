
exec(open('/mnt/files/gtb/wb6.py').read())
import sys
B={'sanddunes':(37.705,-105.565,37.765,-105.495),'grayson':(36.615,-81.555,36.668,-81.490),'greylock':(42.600,-73.215,42.665,-73.135)}
for k in sys.argv[1:]:
    print(k,gt6_fetch(k,B[k]),flush=True)
