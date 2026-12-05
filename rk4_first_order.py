def f(x,y):
    return (x+y**2)
x=float(input("Enter the value  of x: "))
y=float(input("Enter the value of y:"))
xn=float(input("Enter the value of xn: "))
h= float(input("Enter value of h"))
while True:
    if(x==xn):
        break
    k1=h*f(x,y)
    k2=h*f(x+h/2,y+k1/2)
    k3=h*f(x+h/2,y+k2/2)
    k4=h*f(x+h,y+k3)
    y=y+(1/6)*(k1+2*k2+2*k3+k4)
    x=x+h
print("The value is ",y)


Output:
Enter the value  of x: 0.0
Enter the value of y:1.0
Enter the value of xn: 0.2
Enter value of h0.2
The value is  1.2735356600852281
