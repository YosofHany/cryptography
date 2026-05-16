from cryptog import *
print(" ".join(list(map(lambda x:decrypt(decode(x)),input().split(" ")))))
