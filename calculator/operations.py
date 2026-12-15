class Operations:
    @staticmethod
    def add(a: float, b: float) -> float:
        # This method uses only a and b. No object state is needed.
        return a + b

    @staticmethod
    def subtract(a: float, b: float) -> float:
        # This method uses only a and b to compute the difference.
        return a - b

    @staticmethod
    def multiply(a: float, b: float) -> float:
        # This method uses only a and b to compute the product.
        return a * b

    @staticmethod
    def divide(a: float, b: float) -> float:
        # Reject division by zero; otherwise divide a by b.
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b