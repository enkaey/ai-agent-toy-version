from pkg.calculator import Calculator

def test_calculator():
    calc = Calculator()
    
    # Test 1: Basic addition
    print(f"1 + 2 = {calc.evaluate('1 + 2')} (expected 3.0)")
    
    # Test 2: Basic subtraction
    print(f"5 - 3 = {calc.evaluate('5 - 3')} (expected 2.0)")
    
    # Test 3: Precedence (Multiplication before Addition)
    # 1 + 2 * 3 = 1 + 6 = 7
    print(f"1 + 2 * 3 = {calc.evaluate('1 + 2 * 3')} (expected 7.0)")
    
    # Test 4: Precedence (Subtraction before Addition - wait, usually same level)
    # 10 - 2 + 3 = 8 + 3 = 11
    print(f"10 - 2 + 3 = {calc.evaluate('10 - 2 + 3')} (expected 11.0)")

if __name__ == "__main__":
    test_calculator()
