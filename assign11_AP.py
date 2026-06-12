from abc import ABC, abstractmethod

class LibraryItem(ABC):
    total_items = 0 

    def __init__(self, title, year):
        self.title = title
        self.year = year
        LibraryItem.total_items += 1

    @abstractmethod
    def displayInfo(self):
        pass

    @classmethod
    def display_total_items(cls):
        print(f"\nTotal Library Items Created: {cls.total_items}")

class Book(LibraryItem):
    def __init__(self, title, year, author="Unknown"):
        super().__init__(title, year)
        self.author = author

    def displayInfo(self):
        print(f"[Book] Title: '{self.title}' | Year: {self.year} | Author: {self.author}")

class DVD(LibraryItem):
    def __init__(self, title, year, duration, genre):
        super().__init__(title, year)
        self.duration = duration
        self.genre = genre

    def displayInfo(self):
        print(f"[DVD]  Title: '{self.title}' | Year: {self.year} | Duration: {self.duration} mins | Genre: {self.genre}")

if __name__ == "__main__":
    library_collection = [
        Book("The Great Gatsby", 1925, "F. Scott Fitzgerald"),
        Book("Ancient Folktales", 1998), 
        DVD("The Matrix", 1999, 136, "Sci-Fi"),
        DVD("Planet Earth", 2006, 530, "Documentary")
    ]

    print("--- Library Collection ---")
    
    for item in library_collection:
        item.displayInfo()

    LibraryItem.display_total_items()