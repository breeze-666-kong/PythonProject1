def add (a,b):
    return a+b
def sub (a,b):
    return a-b
def mul (a,b):
    return a*b
def div (a,b):
    return a/b
def jisuan(a, b, hanshu):
    return hanshu(a,b)
print(f"计算{jisuan(1,1,add)}")