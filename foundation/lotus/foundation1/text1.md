# Python 语法笔记



## 1. List：列表

像列表这类可变的元素，直接使用=赋值只是起了个别名，并没有重新复制一份，需要使用copy()

```python
a = [1, 2]
b = a
c = a.copy()
a.append(3)
print(b)  # [1, 2, 3]
print(c)  # [1, 2]
```

但 `copy()` 也只是浅复制，外层是新的，里面的小列表还是共用的。全部复制的话就使用`copy.deepcopy(a)`。

```python
a = [[1, 2], [3, 4]]
b = a.copy()
b[0].append(99)
print(a)  # [[1, 2, 99], [3, 4]]
```



## 2. Dict：字典

字典存的是 key-value 对。key 得是不可变的。

- 遍历键值对用 `for name, price in prices.items()`，不要 `for name in prices` 再进去查一次。
- 不要在遍历字典的时候随便增删 key，会报错。一般生成一个新字典更加稳健。

## 3. Lambda：匿名函数

e.g :

```python
square = lambda x: x * x
print(square(5))  # 25
```



`map` 也可以配 lambda，需要加上 `list()`：

```python
nums = [1, 2, 3, 4]
print(list(map(lambda x: x * x, nums)))         # [1, 4, 9, 16]
```



## 4. Decorator：装饰器

```python
from functools import wraps

def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"调用 {func.__name__}")
        result = func(*args, **kwargs)
        print("调用结束")
        return result
    return wrapper

@log_call
def add(a: int, b: int) -> int:
    return a + b

print(add(2, 3))
```

输出是：

```text
调用 add
调用结束
5
```



- 是 `return wrapper`，不是 `return wrapper()`。加了括号就变成定义 add 的时候当场调用 wrapper。

  

## 5. Class、魔法方法和 OOP

### 5.1 类和实例

类就是把“数据”和“操作这些数据的函数”放进同一个东西里。`__init__` 在创建实例的时候自动调用，`self` 指的是当前这个实例，不是类本身。

```python
import random
from data import GIFT_EFFECTS,DIALOGUES

class Character:
    def __init__(self, name, role, affinity=0):
        self.name = name
        self.role = role
        self.affinity = affinity

    def talk(self)->None:
        print(f"你正在和{self.name}对话...")
        
        #补充具体对话，对话内容可以从剧本里面截取 根据主人公的不同，使用不同的对话（你也可以根据好感度的不同/对话次数的不同 改变对话和选项）

        dia = random.choice(DIALOGUES[self.name])
        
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

    def give_gift(self, gift)->None:
        print(f"你送给 {self.name} 一份 {gift}。")
        delta_affinity:int  
        #完成礼物好感度逻辑（送出不同礼物加不同的好感度）并调用 change_affinity（）函数 传入此次好感度变化的数值 value
        if "default" in GIFT_EFFECTS[gift] : #不可以用相等判断
            delta_affinity = GIFT_EFFECTS[gift]["default"]  #default要额外判断
        else:
            delta_affinity = GIFT_EFFECTS[gift][self.name]

            
        Character.change_affinity(self,delta_affinity)
        
        return 

    def change_affinity(self, value):
        self.affinity += value
        print(f"{self.name} 的好感度变化 {value} -> 当前好感度：{self.affinity}")

    def check_ending(self):
        if self.affinity >= 100:
            print(f"恭喜！你和 {self.name} 的故事进入了结局线！")
            return True
        return False
```

| 魔术方法 | 作用 |      
| --- | --- | 
| ____init____ | 初始化实例的各种参数 | 
| ____eq____ | 定义对象之间的比较 |      
| ____len____ | 定义对象的长度 |      
| ____str____ | 定义对象被转化成str时返回什么 | 




### 5.2 OOP ：面向对象编程

**封装**:把一个类型的数据和方法打包放在一个类当中，只对外暴露接口。

**继承**:子类可以复用父类的东西，如果新的类需要基于父类扩展出新的东西，这时就不用额外复制了，而是直接基于父类。

**多态**：一般用继承来实现，相同的方法名作用于不同的子类可以产生不同的效果。

```python
class Animal:
    def speak(self):
        return "..."

class Dog(Animal):
    def speak(self):
        return "汪汪"

class Cat(Animal):
    def speak(self):
        return "喵喵"

animals = [Dog(), Cat()]

for animal in animals:
    print(animal.speak())
```



## 6. re：正则表达式

用于匹配字符串

| 写法 | 含义 |
| --- | --- |
| `\d`、`\w`、`\s` | 数字、单词字符（默认 Unicode，中文也算）、空白 |
| `.` | 任意字符，默认不包括换行 |
| `*`、`+`、`?` | 前面的东西出现 0 次或多次、1 次或多次、0 次或 1 次 |
| `{m,n}` | 前面的东西出现 m 到 n 次 |
| `[...]`、`[^...]` | 括号里任选一个、除了括号里的都行 |
| `()`、`(?:...)` | 捕获分组、只分组但不捕获 |
| `^`、`$` | 整段字符串的开头、结尾；不是默认按每一行 |




`m.group(0)` 是整个匹配，`m.group(1)` 是第一个分组，命名分组就用名字取。`search`、`match`、`fullmatch` 三个别搞混：

```python
import re

print(re.search(r"\d+", "abc123").group())  # 123，整段里找
print(re.match(r"\d+", "abc123"))           # None，只从开头匹配
print(re.fullmatch(r"\d+", "123abc"))       # None，必须整段完全匹配
```

取所有匹配用 `findall` 最省事，但要小心分组会改变它返回的东西：没有分组时返回完整匹配的字符串列表，有一个分组时只返回那个分组，有多个分组时返回元组。

```python
import re

print(re.findall(r"\d+", "a1 b22 c333"))       # ['1', '22', '333']
print(re.findall(r"(\d+)\.(\d+)", "1.2 3.4"))  # [('1', '2'), ('3', '4')]
print(re.findall(r"\d+\.\d+", "1.2 3.4"))      # ['1.2', '3.4']
```

要位置或者每组的详细信息就用 `finditer` 拿 match 对象：

```python
import re

for m in re.finditer(r"\d+", "a1 b22"):
    print(m.group(), m.span())  # 依次是 1 (1, 2) 和 22 (4, 6)
```

还有一个每次都会忘的点是贪婪。`.*` 会尽可能多拿，`.*?` 是足够即可：

```python
import re

html = '<a href="one">1</a><a href="two">2</a>'
print(re.findall(r'href="(.*)"', html))   # ['one">1</a><a href="two']
print(re.findall(r'href="(.*?)"', html))  # ['one', 'two']
```





## 7. 列表推导式

 `[要放进去的东西 for 变量 in 可迭代对象 if 条件]`

可以有多个 `for`，顺序跟普通嵌套循环一样，左边的先跑：

```python
matrix = [[1, 2, 3], [4, 5, 6]]
flat = [x for row in matrix for x in row]
print(flat)  # [1, 2, 3, 4, 5, 6]
```

`if` 的位置不同，意思也不同。写在 `for` 后面的 `if` 是筛选；写在最前面的 `if ... else ...` 是条件表达式，每一项都要对应一个结果：

```python
scores = {"语文": 92, "数学": 58, "英语": 76}
labels = ["及格" if score >= 60 else "不及格" for score in scores.values()]
print(labels)  # ['及格', '不及格', '及格']
```



另外不要写得太复杂，不然过两天就看不懂了。

## 8. Type Hint：类型注释

Python 是动态类型，类型注释默认不影响运行。

变量名 : (数据类型)

函数 -> (返回值)

## 9. Generator 与 yield

生成器只能消费一次，是惰性生成，而不是一次性生成好全部。

```python
def get_numbers():
    yield 1
    yield 2
    yield 3

gen = get_numbers()    # 返回生成器对象，函数体尚未执行
print(next(gen))       # 1
print(next(gen))       # 2
print(next(gen))       # 3
```

---

