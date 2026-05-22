"""def f(x):
  if x == 1 or x == 0:
    return 1
  else:
    return f(x-1)*x
x=int(input("请输入计算的阶乘"))
print(f(x))
"""
ans=1
x=int(input("请输入计算的阶乘"))
if x<0:
  print("阶乘不存在")
else:
  for i in range(1,x+1):
    ans*=i
  print(ans)
