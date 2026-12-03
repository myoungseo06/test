class Mul:
    def forward(self, a,b):
        self.a, self.b=a,b
        return a*b

    def backward(self, dout):
        return dout*self.b, dout*self.a

class Add:
    def forward(self,a,b):
        return a+b

    def backward(self, dout):
        return dout, dout

def run(w,x,b,verbose=True):
    mul, add =Mul(), Add()

    g=mul.forward(w,x)
    f=add.forward(g,b)

    df=1.0
    dg,db=add.backward(df)
    dw,dx=mul.backward(dg)

    df=1.0
    dg,db=add.backward(df)
    dw,dx=mul.backward(dg)

    if verbose:
        print("1. Forward")
        print(f"    g = w*x= {w} x {x} = {g}")
        print(f"    f = g + b = {g} + {b} = {f}\n")
        print("2. Backward")
        print(f"    ∂f/∂f = {df}                       (씨앗)")
        print(f"    ∂f/∂g = {dg}    ∂f/∂b = {db}       (+ 노드: 그대로)")
        print(f"    ∂f/∂w = ∂f/∂g x X = {dg} x {x} = {dw}     (x 노드: 상대값 x)")
        print(f"    ∂f/∂x = ∂f/∂g x w = {dg} x {w} = {dx}     (x 노드: 상대값 w)\n")

    return f, {"w": dw, "x": dx, "b": db, "g": dg, "f":df}

def verify(w,x,b):
    base,grad=run(w,x,b,verbose=False)
    print("3. 검산 - 입력을 1 올리면 f가 얼마나 움직이나")
    print(f"    {'입력':<6}{'원래 f':>8}{'바꾼 뒤 f':>11}{'변화':>8}{'기울기':>9}")
    for name, new in (("w",(w+1,x,b)),
                      ("x", (w,x+1,b)),
                      ("b", (w,x,b+1))):
        after=run(*new, verbose=False)[0]
        print(f"    {name:<6}{base:>8}{after:>11}{after-base:>8}{grad[name]:>9}")

if __name__=="__main__":
    W,X,B=-2.0,5.0,3.0
    run(X,W,B)
    verify(W,X,B)

    print("\n4. f를 x의 함수로 보면 f = w*x+b = -2x+3")
    print(f"    {'x':>4}{'f':>8}")
    for xi in range(3,8):
        print(f"    {xi:>4}{W*xi+B:>8}")
    print("    -> x가 1 늘때마다 f는 2씩 줄어든다 = 직선의 기울기 = ∂f/∂x = w")