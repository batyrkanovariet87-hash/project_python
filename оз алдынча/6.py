
class Book:
    def __init__(self, name,author,):
        self.name =name
        self.author = author

    def info(self):
        print(f"{self.name} автор: {self.author}")

class EBook(Book):
    def __init__(self, name, author, rezerv_MB):
        super().__init__(name, author)
        self.rezerv_MB = rezerv_MB

    def download(self):
        print(f"{self.name} жуктолуудө ({self.rezerv_MB} MB)")

ebook = EBook("нито", "Ариет", 5)
ebook.info()
ebook.download()