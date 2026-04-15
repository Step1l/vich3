def simpson(f,a,b,n):
    h = (b-a)/n
    s1=0
    s2=0
    for i in range(1,n):
        if i%2==0:
            s2+=f(a+i*h)
        else:
            s1+=f(a+i*h)
    return (h/3)*(f(a) + 4*s1+2*s2+f(b))