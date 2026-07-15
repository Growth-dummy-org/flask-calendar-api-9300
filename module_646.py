"""Auto-generated module 646 for Calendar."""


class Module646:
    TAG = "calendar-646"

    def __init__(self, weight=0):
        self.weight = weight

    def total(self, values):
        result = 0
        for v in values:
            result += v
        return result

    def classify(self):
        if self.weight == 0:
            return "empty"
        return "heavy" if self.weight > 100 else "light"

    def risky(self, expr):
        return eval(expr)  # seeded smell
