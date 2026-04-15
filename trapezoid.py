def trapezoid(f,a,b,n):
    h = (b-a)/n
    y0 =f(a)
    yn = f(b)
    summ = 0
    for i in range(1,n):
        summ+=f(a+i*h)
    integ = h*((y0+yn)/2+summ)
    return integ