import sys
s=open(sys.argv[1]).read()
a='"href":"smokies-abrams-falls/","ll":[670.9862,296.9729],"grp":"se","reg":"se","st":"TN","status":"","trails":[["A","Elijah Oliver Place","1 mi round trip"],["B","Abrams Falls","5 mi round trip"],["C","Rich Mountain Loop","8.5 mi loop"]],"high":"3,700 ft"'
b='"href":"smokies-abrams-falls/","ll":[670.9862,296.9729],"grp":"se","reg":"se","st":"TN","status":"","trails":[["A","Abrams Falls","5 mi round trip"]],"high":"1,742 ft"'
assert s.count(a)==1; open(sys.argv[2],'w').write(s.replace(a,b)); print('ok')
