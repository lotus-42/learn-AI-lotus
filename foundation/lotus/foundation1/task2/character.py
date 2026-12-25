import random
from typing import cast
from data import GIFT_EFFECTS,DIALOGUES

class Character:
    def __init__(self, name: str | None, role: str | None, affinity: int = 0) -> None:
        self.name: str | None = name
        self.role: str | None = role
        self.affinity: int = affinity

    def talk(self)->None:
        print(f"你正在和{self.name}对话...")
        
        #补充具体对话，对话内容可以从剧本里面截取 根据主人公的不同，使用不同的对话（你也可以根据好感度的不同/对话次数的不同 改变对话和选项）

        dia = random.choice(DIALOGUES[cast(str, self.name)])
        
        print(dia["text"])
        print(f"选项A：{dia["optionA"]}")
        print(f"选项B：{dia["optionB"]}")
        
        response = input("请输入选择")
        
        if(response in ['a','A']):
            print(f"你的回答是:{dia["optionA"]}") #记得加上引号
        elif response in ['b',"B"]:
            print(f"你的回答是:{dia["optionB"]}")
        else:
            print("请输入合法选项")
            return 
        
        self.change_affinity(5)

    def give_gift(self, gift: str) -> None:
        print(f"你送给 {self.name} 一份 {gift}。")
        delta_affinity:int  
        #完成礼物好感度逻辑（送出不同礼物加不同的好感度）并调用 change_affinity（）函数 传入此次好感度变化的数值 value
        if "default" in GIFT_EFFECTS[gift] : #不可以用相等判断
            delta_affinity = GIFT_EFFECTS[gift]["default"]  #default要额外判断
        else:
            delta_affinity = GIFT_EFFECTS[gift][cast(str, self.name)]

            
        Character.change_affinity(self,delta_affinity)
        
        return 

    def change_affinity(self, value: int) -> None:
        self.affinity += value
        print(f"{self.name} 的好感度变化 {value} -> 当前好感度：{self.affinity}")

    def check_ending(self) -> bool:
        if self.affinity >= 100:
            print(f"恭喜！你和 {self.name} 的故事进入了结局线！")
            return True
        return False
