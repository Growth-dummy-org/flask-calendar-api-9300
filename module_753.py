"""Auto-generated module 753 for Calendar."""


class Module753:
    TAG = "calendar-753"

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
