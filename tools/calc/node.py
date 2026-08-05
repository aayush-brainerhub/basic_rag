from .state import CalculatorState

def calculate(state: CalculatorState):
    expression = state.expression
    result = eval(expression)
    return {"result": result}