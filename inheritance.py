# Hybrid Inheritance
class A:
    def a1(self):
        print("i am class A and function a1 ")

class B(A):
    def b1(self):
        print("i am class B and function b1 ")

class C(A):
    def c1(self):
        print("i am class C and function c1 ")

class E(B):
    def e1(self):
        print("i am class E and function e1 ")

class G(E):
    def g1(self):
        print("i am class G and function g1 ")

class D:
    def d1(self):
        print("i am class D and function d1 ")

class F(C,D):
    def f1(self):
        print("i am class F and function f1 ")


# class is A to G

print("-"*5,"class A","-"*5)
obj_of_A = A()
obj_of_A.a1()

print("-"*5,"class B","-"*5)
obj_of_B = B()
obj_of_B.a1()
obj_of_B.b1()

print("-"*5,"class C","-"*5)
obj_of_C = C()
obj_of_C.a1()
obj_of_C.c1()

print("-"*5,"class D","-"*5)
obj_of_D = D()
obj_of_D.d1()

print("-"*5,"class E","-"*5)
obj_of_E = E()
obj_of_E.a1()
obj_of_E.b1()
obj_of_E.e1()

print("-"*5,"class F","-"*5)
obj_of_F = F()
obj_of_F.a1()
obj_of_F.c1()
obj_of_F.d1()
obj_of_F.f1()

print("-"*5,"class G","-"*5)
obj_of_G = G()
obj_of_G.a1()
obj_of_G.b1()
obj_of_G.e1()
obj_of_G.g1()


'''
----- class A -----
i am class A and function a1 

----- class B -----
i am class A and function a1 
i am class B and function b1 

----- class C -----
i am class A and function a1 
i am class C and function c1 

----- class D -----
i am class D and function d1 

----- class E -----
i am class A and function a1
i am class B and function b1
i am class E and function e1

----- class F -----
i am class A and function a1
i am class C and function c1
i am class D and function d1
i am class F and function f1

----- class G -----
i am class A and function a1
i am class B and function b1
i am class E and function e1
i am class G and function g1

'''