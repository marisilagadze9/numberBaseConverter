n=input("შეიყვანეთ რიცხვი: ")
From=int(input("რომელი სისტემიდან? '2,8,10,16' : "))
To=int(input("რომელ სისტემაში გადაგვყავს? '2,8,10,16' : "))

atobiti=0
l=len(n)-1

for i in range(len(n)):
    digit=n[i]

    if digit=='A':
        value=10
    elif digit=='B':
        value=11
    elif digit=='C':
        value=12
    elif digit=='D':
        value=13
    elif digit=='E':
        value=14
    elif digit=='F':
        value=15
    else:
        value=int(digit)
    
    atobiti=atobiti+value*pow(From,l)
    l-=1

##print(atobiti)

ans=""

while atobiti>0:
    nashti=atobiti%To
    if nashti==10:
        ans='A'+ans
    elif nashti==11:
        ans='B'+ans
    elif nashti==12:
        ans='C'+ans
    elif nashti==13:
        ans='D'+ans
    elif nashti==14:
        ans='E'+ans
    elif nashti==15:
        ans='F'+ans
    else:
        ans=str(nashti)+ans
    
    atobiti//=To

print(ans)