class Rectangle:
    """
    A class representing a rectangle that is iterable.
    When iterated, it yields the length followed by the width in dict format.
    """
    def __init__(self, length: int, width: int):
        if not isinstance(length, int) or not isinstance(width, int):
            raise TypeError("Both length and width must be integers.")
        self.length = length
        self.width = width

    def __iter__(self):
        yield {'length': self.length}
        yield {'width': self.width}

if __name__ == '__main__':
    # Demo and verification of the Rectangle class
    print("=== Custom Rectangle Class Demo ===")
    
    # Initialize a Rectangle instance
    rect = Rectangle(15, 8)
    print(f"Initialized Rectangle with length={rect.length}, width={rect.width}")
    
    print("\nIterating over the Rectangle instance:")
    for item in rect:
        print(f"  Yielded: {item}")
        
    # Verify exact types and values
    items = list(rect)
    assert items[0] == {'length': 15}, "First item should be {'length': 15}"
    assert items[1] == {'width': 8}, "Second item should be {'width': 8}"
    
    print("\nVerification Passed Successfully!")
