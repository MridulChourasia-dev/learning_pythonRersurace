# ==========================================
# EXAMPLE 10: DUNDER METHODS (MAGIC METHODS)
# ==========================================

"""
DUNDER METHODS (Magic Methods)
================================
Definition: Special methods that allow objects to behave like built-in types
Format: Surrounded by double underscores __method__

Common Dunder Methods:
  __init__(): Constructor
  __str__(): String representation (user-friendly)
  __repr__(): Official string representation (developer-friendly)
  __eq__(): Equality comparison (==)
  __lt__(): Less than comparison (<)
  __add__(): Addition operator (+)
  __len__(): Length function
  __call__(): Make object callable like a function
  __getitem__(): Indexing support
  __setitem__(): Assignment via indexing
  __del__(): Destructor

Benefits:
  ✓ Natural syntax: Use operators instead of methods
  ✓ Intuitive: Object behaves like built-in types
  ✓ Pythonic: Follows Python conventions
"""


class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def __str__(self):
        """User-friendly string representation"""
        return f"'{self.title}' by {self.author}"
    
    def __repr__(self):
        """Developer-friendly string representation"""
        return f"Book('{self.title}', '{self.author}', {self.pages})"
    
    def __eq__(self, other):
        """Compare two books by title and author"""
        if not isinstance(other, Book):
            return False
        return self.title == other.title and self.author == other.author
    
    def __lt__(self, other):
        """Compare books by number of pages"""
        return self.pages < other.pages
    
    def __len__(self):
        """Return number of pages"""
        return self.pages
    
    def __add__(self, other):
        """Add two books (return total pages)"""
        if isinstance(other, Book):
            return self.pages + other.pages
        return NotImplemented
    
    def __call__(self, message=""):
        """Make book object callable"""
        return f"Reading {self.title}{' - ' + message if message else ''}"


print("=" * 50)
print("EXAMPLE 10: Dunder Methods (Magic Methods)")
print("=" * 50)

book1 = Book("Python Basics", "John Doe", 300)
book2 = Book("Python Advanced", "Jane Smith", 400)

print(f"str(): {str(book1)}")
print(f"repr(): {repr(book1)}")
print(f"Equality: {book1 == book2}")
print(f"Less than: {book1 < book2}")
print(f"Length: {len(book1)} pages")
print(f"Addition: {book1 + book2} total pages")
print(f"Callable: {book1('Chapter 1')}")
