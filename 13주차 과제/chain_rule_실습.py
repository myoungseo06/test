class Dot:
    def forward(self,w,x):
        self.w, self.x=w,x
        return sum(wi*xi for wi, xi in zip(w,x))

    def backward(self, dout):
        dw=[dout*xi for xi in self.x]
        dx=[dout*wi for wi in self.w]
        return dw, dx

class Add:
    def forward(self, g, b):
        return g+b

    def backward(self, dout):
        return dout, dout

def forward_backward(w, x, b):
    dot, add = Dot(), Add()

    g=dot.forward(w,x)
    f=add.forward(g,b)

    df=1.0
    dg, db=add.backward(df)
    dw, dx=dot.backward(dg)

    return f,g,{"f": df, "g": dg, "b": db, "w": dw, "x": dx}

def numeric_grad(w,x,b,eps=1e-6):
    def f_of(w,x,b):
        return sum(wi*xi for wi, xi in zip(w,x))+b

    base=f_of(w,x,b)
    dw=[(f_of(w[:i]+[w[i]+eps]+w[i+1:],x,b)-base)/eps for i in range(len(w))]
    dx=[(f_of(w,x[:i]+[x[i]+eps]+x[i+1:],b)-base)/eps for i in range(len(x))]
    db=(f_of(w,x,b+eps)-base)/eps
    return dw, dx, db

if __name__=="__main__":
    w,x,b=[2.0,4.0],[3.0,5.0],5.0

    f,g,grad=forward_backward(w,x,b)
    print(f"입력         w={w}  x={x}  b={b}")
    print(f"순방향       g= w.Tx = {g}     f = g+b = {f}\n")

    print("역방향 (연쇄법칙)")
    print(f"  ∂f/∂f = {grad['f']}        ← 씨앗")
    print(f"  ∂f/∂g = {grad['g']}        ← 덧셈: 그대로")
    print(f"  ∂f/∂b = {grad['b']}        ← 덧셈: 그대로")
    print(f"  ∂f/∂w = {grad['w']}   ← 곱셈: x가 그대로 나옴")
    print(f"  ∂f/∂x = {grad['x']}   ← 곱셈: w가 그대로 나옴\n")

    nw, nx, nb=numeric_grad(w,x,b)
    print("수치 미분으로 검산")
    print(f"  ∂f/∂w ≈ {[round(v, 6) for v in nw]}")
    print(f"  ∂f/∂x ≈ {[round(v, 6) for v in nx]}")
    print(f"  ∂f/∂b ≈ {round(nb, 6)}\n")

    print("b를 1 올리면?  f:", f, "→", forward_backward(w, x, b + 1)[0], " (+1)")
    print("w₁을 1 올리면? f:", f, "→",
        forward_backward([w[0] + 1, w[1]], x, b)[0], f" (+{x[0]} = x₁)")