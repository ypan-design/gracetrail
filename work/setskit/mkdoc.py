import json,datetime
P={p['code']:p for p in json.load(open('posts.json'))}
A={}
def ids(s): return s.split()
A['phenom-moonbow']=(ids('127014cb7942edd6fe6cbdcc0684ec03 6482b0e65f4a03637338412c68ed4350 9a33094974510e85c5fbaf89f0fd21db 2469dabd9c52ecfd16d576d6c0e4be3d e34a8db8b08292362d7341449652aaf7 7de9ba9b214fd4587163778f67a90c5c 8a5ac5547ad1e371a7d8f6aaeaa01b6a 72f7f692f21348df9a6d1d9b3d6d2b18'),'1gonRXnvpY7M8nRLyt6g_pKLPOOp9fhVi')
A['phenom-firefall']=(ids('6138f8a28ec0b89ceead265902270c19 8c263d1238c7b833d8c79cb68347a951 31ac073dd52aacd7ea617250f7996ce4 4352324ff3c80ab8847b29af1717e00f a204af786f3e50817e9387853d3b54c3 66d853681f0f9176dbad5adfc126c75a 4e0cd7ed1ac7cc8cf3208de3a00a1993 990d5f552420bad8f3b5a9191dcdc046'),'1uz-9ebkCf-zwdjMZpHXf5ht5nun2f6fY')
A['phenom-sailing-stones']=(ids('29909a980e6db9a3280c247456eaf83f a1e034637b09b84fbe358f85322d562f 0216fdf2079876a135c4882d625fe021 9a569f2c94b6d51f0178701a028a2630 6a392126aa91856f23a3ebeb2eb7d7b0 a5b25377cbdb294fd750a32e1f4070d1 b1529c74c76777c5dc46349a7b3f87e3 9d9eb4e2a2a8b50e247ca9994dc790f2'),'18FHOvoub4__IKDNPu81qiRMmzYhYCpxA')
A['phenom-glowing-waves']=(ids('73afaaa806321649c4504cd67095a0ce 45377998fff7c666fc765ee0c561a371 7d16341df5f903a2fbfca484f9f199ce 001979ce4d53f693fe13051c4cb1fccb e8f325b8584a8e46c2f477fc98081208 d9fa5b39adef8972e879324fad52aff1 c8c6b5c9b57192a26e773de04bb2200d ebc242ec7b57dc77bfef72e40c3fc0fc'),'1JKeI9rKrvTgoY82xrLhSj4vRNBTsqmZ9')
A['phenom-superbloom']=(ids('85610f2637e4688f02ad7113ef7ce55a 0e9d5d17168e4a93cac5cebc76a1dfac 69bb305235753621be82b00ace301bbd 53d1c82d957633632655fe981a949039 72a89c19a891e3d10d1d45be8fd72f1c 45ce453b63f2be9f0ec6f7f710817510 b86e418b41bdf9e09e2af4215c17f5f6 2fd85e2aa679195c3c6f38437b27e927'),'1wT9ls3aiotqDY7qWw7FfENyr2_l1RLNB')
now=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
b=lambda i:'/_blob/'+i
def base(c,by,src):
    p=P[c]; return dict(code=c,t=p['t'],p=p['p'],x=p['x'],st='pending',d='',k='_'+c,at=now,by=by,src=src)
if __name__=='__main__':
    for c,(i,z) in A.items():
        assert len(i)==8
        d=base(c,'daily',f'Drive 05-GracesTrail/12-DailySets/GracesTrail_{P[c]["name"]}.zip (id {z})')
        d.update(m=[{'u':b(x)} for x in i[:7]],th=b(i[7]),n=7)
        json.dump(d,open(f'docs/{c}.json','w'),ensure_ascii=False)
