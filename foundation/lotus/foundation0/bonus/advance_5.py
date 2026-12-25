import re

rule =re.compile(r"[a-zA-Z0-9]{6,18}")

password = input()

if rule.fullmatch(password):
    print("格式正确")
else:
    print("格式错误")