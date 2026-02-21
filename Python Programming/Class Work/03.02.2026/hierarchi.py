class A ():
    def fun1(self):
        print("Method 1")

class B(A):
    def fun2(self):
        print("Method 2")

class C(B):
    def fun3(self):
        print("Method 3")

obj = B()
obj1 =C()
obj.fun1()
obj1.fun2()
obj1.fun3()


