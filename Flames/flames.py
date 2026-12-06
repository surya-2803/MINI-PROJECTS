meanings = {
    "F": "Friends",
    "L": "Lovers",
    "A": "Affectionate",
    "M": "Marriage",
    "E": "Enemies",
    "S": "Siblings",
}
def flames():
    while True:
        name1 = (input("Enter the first name (without any space) : ")).lower()
        name2 = (input("Enter the second name (without any space) : ")).lower()
        if " " in name1 or " " in name2:
            print("Try again without spaces")
        else:
            break
    n1=list(name1)
    n2=list(name2)
    n11=list(name1)
    n22=list(name2)
    for i in n1:
        if i in n2:
            n11.remove(i)
            n22.remove(i)
    size_of_tot_letters= len(n11+n22)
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

while True:
    x=input("\n Type yes to try FLAMES or no to exit:").lower()
    if x == "yes":
        flames()
    else:
        print("Thank You for your Time")
        break