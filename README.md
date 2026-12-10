Introduction and Overview
4 Principle of OOPs
1. Inheritance
It is a process by which one class takes on the attributes and methods of another. Newly formed classes are called child class, and the classes that child classes are derived from are called parent classes.

Child classes inherit all of the parent's attributes and methods but can also extend and overrites attributes and methods that are unique to themelves.

2. Polymorphism
"Many Shapes"

we can write a code that works on the superclass, and it will work with any subclass type as well.

Gives a way to use a class exactly ikes its parents, but each child class keeps its own methods as they are.
3. Encapsulation
Encapsulation is the mechanism of hiding data implementation.

Instance variable are kept private and accessor method are made public to achieve this. With this, we restrict access to public methods (getter/setter).

Instance method are also kept private.

4. Abstraction

Abstraction can be thought of as a natural extension of encapsulation.
Applying abstraction means that each bject should only expose a high-level mechanism for using it.

This mechanism should hide internal implementation details.
It should only reveal operation relivent for the other objects.

Class are the blueprint
instance which is also called object 

Class attribute : This can be used in the class instance and in multiple instances
instance attribute : these are only tight for one instance

instance attributes : defined in __init__(self)