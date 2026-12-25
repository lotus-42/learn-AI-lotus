import datetime
import functools
from collections.abc import callable

def dec(func) ->callable:
    def wrapper():
        print(f"函数名称:{func.__name__}")
        
        start_time = datetime.now()
        func()
        end_time = datetime.now()
        
        run_time = end_time-start_time
        
        print(f"开始时间：{start_time}")
        print(f"结束时间：{end_time}")
        print(f"持续时间：{run_time}")
    
    return wrapper #没写括号，所以不会立即执行函数

def func():
    pass

func = dec(func)
func()