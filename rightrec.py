def rightrec(f,a,b,n):
    h = (b-a)/n
    summ =0
    for i in range(1,n+1):
        summ+=f(a+h*i)
    return h*summ