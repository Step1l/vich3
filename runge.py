
def runge(method,f,a,b,eps,k):
    n=4
    I0  = method(f,a,b,n)
    for i in range(100):
        n=n*2
        I1 = method(f, a, b, n)
        if (abs(I0-I1)/(2**k-1))<eps:
            break
        print(f"{(abs(I0 - I1) / (2 ** k - 1))} >= eps = {eps}")
        I0=I1
    else:
        raise Exception("Метод не сошелся")
    return I1,n,I0