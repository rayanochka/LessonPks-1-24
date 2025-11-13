# *args - arguments
def add(*args):
    total = 0
    for i in  args:
        total+=i
        print(total)
add(4,4,4,5,5,5,7,7,7)
########## **kwargs - keyworld arguments
def pets (owner,**kwargs):
    print(owner)
    for k,v in kwargs.items():
        print(k,v)

        pets ('Aliya' , cat='Felix', dog='Bobik', city='Bishkek',age=18)

###### комбинация
def demo(*args,**kwargs):
    print(args)
    print(kwargs)

demo (70030101010,180,90,name='Gena', prof='Слесарь')
####
class Student:
    def __init__(self,name**kwargs):
        self.name = name
        self.kwargs = kwargs

    def info (self):
      print(f"name: {self.name}")
      for i,v in self.kwargs.items():
          print(f"{i}:{v}")

          s= Student('Oleg', car='Gelik', home='JK Muras',children='Vanya')
          s.info()
             




import re #регулярные выраажение

my_str = 'rgr4fef45ferefer456rgrggr6789'
nums = re.findall('[0-9]'+ my_str)
result = f"({','.join(nums)})"
print(result)



