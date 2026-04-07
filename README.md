# 🔷 Hybrid Inheritance in Python

This project demonstrates **Hybrid Inheritance** in Python using multiple classes.

---

## 📌 What is Hybrid Inheritance?

Hybrid Inheritance is a combination of:

* Single Inheritance
* Multiple Inheritance
* Multilevel Inheritance

It allows a class hierarchy to use different types of inheritance together.

---

## 📂 Class Structure

```
        A
       / \
      B   C
      |    \
      E     F
      |    / \
      G   C   D
```

---

## 🧱 Classes Description

* **Class A** → Base class
* **Class B & C** → Inherit from A
* **Class E** → Inherits from B (Multilevel)
* **Class G** → Inherits from E (Multilevel)
* **Class D** → Independent class
* **Class F** → Inherits from C and D (Multiple Inheritance)

---

## 💻 Code

```python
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

class F(C, D):
    def f1(self):
        print("i am class F and function f1 ")
```

---

## ▶️ Output

```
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
```

---

## 🚀 Key Concepts Covered

* Inheritance in Python
* Method reuse
* Multiple inheritance
* Multilevel inheritance
* Hybrid inheritance structure

---

## 📖 Conclusion

This example shows how Python supports **Hybrid Inheritance**, allowing flexible and reusable code structure using multiple inheritance types.

---

## ⭐ Author

* Python Learner 🚀

---
