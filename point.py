class Point:
    def __init__(self, x, y, z=0):
        self.x = x
        self.y = y
        self.z = z

    def distance(self, other):
        return ((self.x - other.x)**2 + (self.y - other.y)**2 + (self.z - other.z)**2) ** 0.5

if __name__ == "__main__":
    # Instantiate points and print distance after class definition
    p1 = Point(1, 2)
    p2 = Point(4, 6, 0)
    print(p1.distance(p2))
    p2 = Point(4, 6, 0)
    print(p1.distance(p2))