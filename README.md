# 🐶🐱 Pet System (Python OOP Mini Project)

## 📌 Overview

This project is a simple **Pet System** built using **Object-Oriented Programming (OOP)** concepts in Python.

The system models different types of pets, such as **Dogs** and **Cats**, and demonstrates how common characteristics and behaviors can be defined in a parent class while allowing subclasses to provide their own specific implementations.

The project focuses on understanding **Abstraction**, **Inheritance**, and **Polymorphism** using Python's `abc` module.

---

## 🎯 Objectives

- Practice implementing abstract classes in Python
- Understand the concept of method overriding
- Learn how inheritance reduces code duplication
- Model real-world entities using OOP principles

---

## 🧠 OOP Concepts Used

### 1. Abstraction

The `Animal` class is defined as an **abstract class** using Python's `ABC` module.

```python
class Animal(ABC):
```

It contains the abstract method:

```python
@abstractmethod
def make_sound(self):
    pass
```

This ensures that every subclass must provide its own implementation of the `make_sound()` method.

---

### 2. Inheritance

The `Dog` and `Cat` classes inherit from the `Animal` class.

```text
Animal
   │
   ├── Dog
   │
   └── Cat
```

This allows common attributes to be defined once in the parent class and reused by all child classes.

---

### 3. Polymorphism (Method Overriding)

Both subclasses implement the `make_sound()` method differently.

```python
class Dog(Animal):
    def make_sound(self):
        print("Bhow bhow!")
```

```python
class Cat(Animal):
    def make_sound(self):
        print("Meow Meow!")
```

The same method name produces different behaviors depending on the object type.

---

## 🏗️ Project Structure

### 🐾 Animal (Abstract Class)

#### Attributes

- `name` – Name of the pet
- `age` – Age of the pet

#### Methods

- `make_sound()` _(abstract method)_

#### Responsibilities

- Define common properties shared by all animals
- Enforce implementation of the `make_sound()` method in subclasses

---

### 🐱 Cat Class

#### Inherits From

- `Animal`

#### Responsibilities

- Represent a cat object
- Define the sound made by a cat

#### Sound

```text
Meow Meow!
```

---

### 🐶 Dog Class

#### Inherits From

- `Animal`

#### Responsibilities

- Represent a dog object
- Define the sound made by a dog

#### Sound

```text
Bhow bhow!
```

---

## 🚀 Features

- Create pet objects with name and age
- Store common pet information in a parent class
- Generate different sounds based on pet type
- Demonstrate abstraction through abstract methods
- Showcase inheritance and method overriding

---

## 📂 Example Usage

```python
c1 = Cat("Spookie", 12)
c1.make_sound()

d1 = Dog("Henry", 18)
d1.make_sound()
```

---

## 💻 Sample Output

```text
Meow Meow!
Bhow bhow!
```

---

## 📖 What I Learned

Through this project, I learned:

- How to create and use abstract classes in Python
- The purpose of the `@abstractmethod` decorator
- How inheritance promotes code reusability
- How method overriding enables polymorphism
- How to model real-world entities using OOP concepts

---

## 🔮 Future Improvements

Possible enhancements include:

- Add a `display_info()` method to show pet details
- Introduce additional animal types such as `Bird` or `Rabbit`
- Track pet vaccination records
- Implement feeding schedules
- Build a Pet Management System using these classes
- Create a graphical interface using Tkinter

---

## 🛠️ Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- `abc` module (`ABC`, `abstractmethod`)

---

## 👩‍💻 Author

Developed as part of my Python OOP learning journey to strengthen understanding of abstraction, inheritance, and polymorphism through real-world examples.
