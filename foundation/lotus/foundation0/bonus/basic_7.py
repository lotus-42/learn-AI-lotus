class goods:
    def __init__(self ,id:str ,name:str ,price:int ,all:int ,left:int):
        self.__id =id #双下划线表示私有变量
        self.__name =name
        self.__price =price
        self.__all =all
        self.__left= left
        
    def display(self) -> None:
        print(f"序号: {self.__id}")
        print(f"商品名: {self.__name}")
        print(f"单价: {self.__price}")
        print(f"总数量: {self.__all}")
        print(f"剩余数量: {self.__left}")
        print(f"已售出数量: {self.__all - self.__left}")
        
    def income(self) ->float:
        return self.__price*(self.__all-self.__left)
    
    """def setdata(self, id=self.__id, name=self.__name, price=self.__price, all=self.__all, left = self.__left) -> None:
        不可以这样写,因为self不在作用域里面
    """
    def setdata(self, id=None, name=None, price=None,
                all=None, left=None) -> None:
        if id is not None:
            self.__id = id
        if name is not None:
            self.__name = name
        if price is not None:
            self.__price = price
        if all is not None:
            self.__all = all
        if left is not None:
            self.__left = left