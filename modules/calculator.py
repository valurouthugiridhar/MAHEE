"""
Calculator Module
-----------------
Handles mathematical calculations for MAHEE.
"""


class Calculator:

    def calculate(self, expression):
        """
        Calculates a mathematical expression.

        Example:
        25+10
        100/5
        12*8
        """

        try:
            answer = eval(expression)
            return f"The answer is {answer}"

        except Exception:
            return "Sorry, I couldn't calculate that."