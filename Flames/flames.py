meanings = {
    "F": "Friends",
    "L": "Lovers",
    "A": "Affectionate",
    "M": "Marriage",
    "E": "Enemies",
    "S": "Siblings",
}
name1=(input("Enter the first name: ")).lower()
name2=(input("Enter the second name: ")).lower()
name1=list(name1)
name2=list(name2)
n1=list(name1)
n2=list(name2)
for l in name1:
    if l=='':
        n1.remove(l)
for k in name2:
    if k =='':
        n2.remove(k)
n11=n1
n22=n2
for i in n1:
    if i in n2:
        n11.remove(i)
        n22.remove(i)
size_of_tot_letters= len(n1+n2)
print(n11+n22,'Letters=',size_of_tot_letters)
f=list('FLAMES')
index=0
if len(n11+n22)==0:
    print('SOMETHING IS WRONG WITH YOU!')
else:    
    while len(f) != 1:
        index= (index+size_of_tot_letters -1)% len(f)
        f.pop(index)
relationship=f[0]
print(f'The realtionship is {relationship}: {meanings[relationship]}')