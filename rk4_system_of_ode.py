def f(x,y,z):
    return (y+z)
def g(x,y,z):
    return (y-z)
x=float(input("Enter the value  of x: "))
y=float(input("Enter the value of y:"))
z=float(input("Enter the value of z:"))
xn=float(input("Enter the value of xn: "))
h= float(input("Enter value of h:"))
while True:
    if(x>=xn):
        break
    k1=h*f(x,y,z)
    l1=h*g(x,y,z)
    k2=h*f(x+h/2,y+k1/2,z+l1/2)
    l2=h*g(x+h/2,y+k1/2,z+l1/2)
    k3=h*f(x+h/2,y+k2/2,z+l2/2)
    l3=h*g(x+h/2,y+k2/2,z+l2/2)
    k4=h*f(x+h,y+k3,z+l3)
    l4=h*g(x+h,y+k3,z+l3)
    y=y+(1/6)*(k1+2*k2+2*k3+k4)
    z=z+(1/6)*(l1+2*l2+2*l3+l4)
    x=x+h
print("The value is ",y)
print("The value is ",z)


output:
Enter the value  of x: 0.0
Enter the value of y:1.0
Enter the value of z:0.0
Enter the value of xn: 0.6
Enter value of h:0.2
The value is  2.0566942450915557
The value is  0.6745986518281482
