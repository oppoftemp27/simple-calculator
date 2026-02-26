#!/usr/bin/env python3
"""
Unit tests for calculator.py
"""

import sys
from calculator import add, subtract, multiply, divide


def test_add():
    """Test addition."""
    assert add(10, 5) == 15
    assert add(-5, 5) == 0
    assert add(2.5, 2.5) == 5.0
    print("[PASS] Addition tests passed")


def test_subtract():
    """Test subtraction."""
    assert subtract(10, 5) == 5
    assert subtract(5, 10) == -5
    assert subtract(0, 0) == 0
    print("[PASS] Subtraction tests passed")


def test_multiply():
    """Test multiplication."""
    assert multiply(10, 5) == 50
    assert multiply(-5, 5) == -25
    assert multiply(0, 100) == 0
    print("[PASS] Multiplication tests passed")


def test_divide():
    """Test division."""
    assert divide(10, 5) == 2
    assert divide(10, 2) == 5.0
    assert divide(1, 2) == 0.5
    print("[PASS] Division tests passed")


def test_divide_by_zero():
    """Test division by zero error."""
    try:
        divide(10, 0)
        print("[FAIL] Division by zero test FAILED - no error raised")
        return False
    except ValueError as e:
        assert str(e) == "Cannot divide by zero!"
        print("[PASS] Division by zero error handling passed")
        return True


def main():
    """Run all tests."""
    print("=" * 40)
    print("Running Calculator Tests")
    print("=" * 40)
    
    try:
        test_add()
        test_subtract()
        test_multiply()
        test_divide()
        test_divide_by_zero()
        
        print("\n" + "=" * 40)
        print("[SUCCESS] ALL TESTS PASSED!")
        print("=" * 40)
        return 0
    except AssertionError as e:
        print(f"\n[FAIL] Test failed: {e}")
        return 1
    except Exception as e:
        print(f"\n[FAIL] Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
