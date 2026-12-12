class Book:
    def __init__(self,title,pages):
        self.title = title
        self.pages = pages
    def __str__(self):
        return f"Title: {self.title}, Pages: {self.pages}"
    def __len__(self):
        return self.pages
    def __add__(self,other):
        return self.pages + other.pages
    def __sub__(self,other):
        return self.pages - other.pages
b = Book("AR Series",200)
b1 = Book("Wishing You",150)
print(b+b1)
print(b - b1)
print(b)
print(len(b))
print(b1)
print(len(b1))
