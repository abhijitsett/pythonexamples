
class Constant2:
    __PI = 3.14

    @classmethod
    def get_pi(cls):
        return cls.__PI

print(Constant2.get_pi())  # Output: 3.14