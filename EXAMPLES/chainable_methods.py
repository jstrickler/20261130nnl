from typing import Self

class Person:
    def __init__(self):
        self.first_name = ""
        self.last_name = ""
        self.city = ""
        self.state = ""

    def add_first_name(self, first_name: str) -> Self:
        self.first_name = first_name
        return self

    def add_last_name(self, last_name: str) -> Self:
        self.last_name = last_name
        return self
    
    def add_city(self, city: str) -> Self:
        self.city = city
        return self

    def add_state(self, state: str) -> Self:
        self.state = state
        return self

    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name}, {self.city}/{self.state}"

    def __repr__(self) -> str:
        return f"{type(self).__name__}()"

if __name__ == "__main__":
    s = ( # parens needed for multiline code
        Person()
        .add_first_name('Guido')
        .add_last_name('Van Rossum')
        .add_city('Palo Alto')
        .add_state('CA')
    )
    print(s)
