def total(*num):
   print("sum=",sum(num))
def detail(**data):
   for i,j in data.items():
     print(f"{i}:{j}")
detail(name="siva",age=27,course="python",batch=2025)
total(1,2,10)