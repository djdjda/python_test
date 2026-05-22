
ans=[1,1]
for i in range(98):
  ans.append(ans[-2]+ans[-1])
print(ans)
"""from functools import lru_cache
a = []
@lru_cache(maxsize=None)
def f(x):
  if x == 1 or x == 2:
    return 1
  elif x<1:
    return 0
  else:
    return f(x-1)+f(x-2)
for i in range(1,101):
  a.append(f(i))
print(a)"""