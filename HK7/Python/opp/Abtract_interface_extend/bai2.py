from abc import ABC, abstractmethod
# Lớp trừu tượng
class Animal(ABC):
    # pt trừu tượng
    @abstractmethod
    def make_sound(self):
        pass
    # phương thức không trừu tượng
    def move(self):
        return "di chuyển...."
# lớp trừu tượng kế thừa từ Animal
class Mamal(Animal):
    # thêm 1 hoặc nhiều pt trừu tượng
    @abstractmethod
    def feed_milk(self):
        pass
class Dog(Mamal):
    def make_sound(self):
        return "woof"
    def feed_milk(self):
        return "abc xyx"
# lớp Puppy kế thừa từ Dog
class Pubby(Dog):
    def ab_move(self):
        return "Tôi là pubby"
dog=Dog()
print(dog.make_sound())
print(dog.move())
print(dog.feed_milk())
bup=Pubby()
print(bup.make_sound())
print(bup.feed_milk())
print(bup.ab_move())