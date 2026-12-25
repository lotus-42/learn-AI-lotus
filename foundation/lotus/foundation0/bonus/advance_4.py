class MyZoo:
    def __init__(self,animals:dict={}):
        print("My Zoo!")
        self.animals=animals
        
    def __str__(self)->str: 
        animals = self.animals
        return str(animals) #直接str()修改即可
    
    def __eq__(self1,self2)->bool:
        if self1.animals.keys==self2.animals.keys:
            return True
        return False
    
    def __len__(self)->int:
        return sum(i for i in self.animals.values)