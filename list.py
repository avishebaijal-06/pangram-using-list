a=input("enter the sentence").lower()
# for i in a:
  # print i
alphabet=[]
for i in a :
  if i.isalpha():
    if not i in alphabet:
      alphabet.append(i)
print (alphabet)
if (len(alphabet)==26):
  print("it is a panagram")
else:
  print("It is not a panagram")
  