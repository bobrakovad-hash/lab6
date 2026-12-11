class Book:
    def __init__(self, title, author, year, genre, read=False):
        self.title = title
        self.author = author
        self.year = int(year)
        self.genre = genre
        self.read = read
    @property
    def duration(self):
        return None
    def __str__(self):
        mark = "+" if self.read else "-"
        return f"{mark} {self.title} — {self.author} ({self.year}, {self.genre})"
    def to_dict(self):
        return {"title": self.title, "author": self.author, "year": self.year, "genre": self.genre, "read": self.read}
class AudioBook(Book):
    def __init__(self, title, author, year, genre, read=False, minutes=0):
        super().__init__(title, author, year, genre, read)
        self.minutes = int(minutes)
    @property
    def duration(self):
        return self.minutes
    def __str__(self):
        return super().__str__() + f" [аудио, {self.minutes} мин]"
    def to_dict(self):
        d = super().to_dict()
        d["type"] = "audio"
        d["minutes"] = self.minutes
        return d
def book_from_dict(d):
    if d.get("type") == "audio":
        return AudioBook(d["title"], d["author"],  d["year"], d["genre"], d["read"], d.get("minutes", 0))
    return Book(d["title"], d["author"], d["year"],d["genre"], d["read"])
class Library:
    def __init__(self):
        self._books = []
    @property
    def books(self):
        return tuple(self._books)
    def add(self, book):
        self._books.append(book)
    def delete(self, title):
        for b in self._books:
            if b.title.lower() == title.lower():
                self._books.remove(b)
                return True
        return False
    def find(self, query):
        if not query.strip():
            return []
        q = query.lower()
        return [b for b in self._books
                if q in b.title.lower() or q in b.author.lower()]
    def mark_read(self, title):
        for b in self._books:
            if b.title.lower() == title.lower():
                b.read = True
                return True
        return False
    def filter_by_genre(self, genre):
        return [b for b in self._books if b.genre.lower() == genre.lower()]
    def read_books(self):
            return [b for b in self._books if b.read]
    def genre_books(self, genre):
        return [b for b in self._books if b.genre.lower() == genre.lower()]
    def titles(self):
        return [b.title for b in self._books]
