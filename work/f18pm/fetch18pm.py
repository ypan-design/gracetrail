exec(open('/mnt/files/gtb/wb6.py').read())
BB={"kilgore":[39.680,-76.434,39.697,-76.412],"ozone":[35.874,-84.818,35.888,-84.802],"mccloud":[41.232,-122.032,41.250,-122.000],"feather":[39.605,-121.290,39.655,-121.245],"lewis":[46.138,-121.905,46.178,-121.820]}
for k,b in BB.items():
    try: print(k,gt6_fetch(k,b,15),flush=True)
    except Exception as ex: print(k,'ERR',ex,flush=True)
