def leftrec(f,a,b,n):
    h = (b-a)/n
    summ =0
    for i in range(n):
        summ+=f(a+h*i)
    return h*summwqrrr