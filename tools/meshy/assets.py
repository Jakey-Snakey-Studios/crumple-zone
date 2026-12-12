# Crumple Zone Meshy round (Dec 12, 2026): street props and parked cars. Run: python3 run.py ; then python3 fetch.py
P="single game prop, three-quarter view from slightly above, whole object visible and centred, plain light grey background, soft even studio lighting, realistic PBR materials, modern North American city street"
V="single realistic parked car, three-quarter front view from slightly above, whole car visible and centred, plain light grey background, soft even studio lighting, realistic PBR car paint, glass and rubber, generic design with no logos, badges or text, plain white body paint"
IMG={}
A=[]
def pr(g,k,p,poly=3000,q='t2'): A.append(dict(game=g,key=k,kind='prop',q=q,prompt=p+', '+P,poly=poly))
def car(g,k,p,poly=6000): A.append(dict(game=g,key=k,kind='prop',q='t2',prompt=p+', '+V,poly=poly))
G='crumple-zone'
pr(G,'streetlight',"modern grey steel city street light pole about 8 metres tall with a single curved arm and an LED lamp head, round concrete footing",poly=2000)
pr(G,'cone',"orange traffic safety cone with two white reflective bands and a square black rubber base",poly=1000)
pr(G,'barrel',"orange and white striped plastic construction drum barrel with a black rubber base ring",poly=1500)
pr(G,'trashbin',"dark green metal city litter bin with a domed lid and a slotted side",poly=1500)
pr(G,'hydrant',"red cast-iron North American fire hydrant with silver caps and chains",poly=1500)
pr(G,'bench',"city park bench with dark green painted wooden slats and black cast-iron legs and armrests",poly=2000)
pr(G,'busshelter',"modern city bus shelter with a steel frame, glass side and back panels, a flat roof and a bench inside, no posters or text",poly=3000)
pr(G,'barrier',"grey concrete jersey highway barrier with weathered edges, about 3 metres long",poly=800)
car(G,'car_sedan',"modern four-door mid-size family sedan")
car(G,'car_hatch',"small modern five-door hatchback")
car(G,'car_wagon',"1990s boxy station wagon with roof rails")
car(G,'car_suv',"modern mid-size five-door SUV crossover")
car(G,'car_pickup',"full-size four-door pickup truck with an open bed")
