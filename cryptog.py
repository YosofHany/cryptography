def SF(N):
 for i in range(2,int(N/2)+3):
  if(N%i==0):return i
 return N
def nprime(n):
 c=1
 for i in range(2,9*n):
  if(SF(i)==i):
   if(c>=n):return i
   else:c+=1
def primen(NN):
 if(SF(NN)==NN):
  i,I=0,1
  while True:
   I+=1
   if(SF(I)==I):i+=1
   if(I==NN):return i
 return None
def fact(nnn):
 n=nnn
 result=[]
 while(True):
  f=SF(n)
  if(f==n):
   result.append(int(n))
   return result
  else:
   result.append(f)
   n/=f
def incrypt(str):
 result=1
 i=1
 for c in str:
  result*= nprime(6*(ord(c)-97)+i)
  i+=1
 return result
def incode(n):
 nn,result,p,D=n,[],1,lambda x:chr(x+48) if x<10 else chr(x+87)
 while True:
  result.append((nn%(32**p))//(32**(p-1)))
  if(32**p>nn):return "".join(list(map(D,reversed(result))))
  p+=1
def decrypt(cod):
 arr=fact(cod)
 result=[' ']*6
 i=0
 for e in arr:
  x=primen(e)
  result[((x-1)%6)]=chr(((x-1)//6)+97)
  i+=1
 result="".join(result)
 result=result.strip()
 return result
def decode(cod):
 d=lambda x:ord(x)-48 if ord(x)<58 else ord(x)-87
 arr=list(reversed(cod))
 r=0
 for i in range(len(cod)):r+=d(arr[i])*32**i
 return r
