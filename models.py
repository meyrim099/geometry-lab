class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height

    def __str__(self):
        return f"Rectangle({self._width}x{self._height})"

 def area(self):
        return self._width * self._height