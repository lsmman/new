#!/usr/bin/env python3
"""
Calculator Test Suite
계산기 기능을 테스트하는 코드
"""

import unittest
from calculator import Calculator


class TestCalculator(unittest.TestCase):
    """계산기 테스트 클래스"""
    
    def setUp(self):
        """각 테스트 전에 실행되는 설정"""
        self.calc = Calculator()
    
    def test_add(self):
        """덧셈 테스트"""
        self.assertEqual(self.calc.add(2, 3), 5)
        self.assertEqual(self.calc.add(-1, 1), 0)
        self.assertEqual(self.calc.add(0, 0), 0)
        self.assertEqual(self.calc.add(2.5, 3.5), 6.0)
    
    def test_subtract(self):
        """뺄셈 테스트"""
        self.assertEqual(self.calc.subtract(5, 3), 2)
        self.assertEqual(self.calc.subtract(0, 5), -5)
        self.assertEqual(self.calc.subtract(10, 10), 0)
        self.assertEqual(self.calc.subtract(3.5, 1.5), 2.0)
    
    def test_multiply(self):
        """곱셈 테스트"""
        self.assertEqual(self.calc.multiply(3, 4), 12)
        self.assertEqual(self.calc.multiply(-2, 3), -6)
        self.assertEqual(self.calc.multiply(0, 100), 0)
        self.assertEqual(self.calc.multiply(2.5, 4), 10.0)
    
    def test_divide(self):
        """나눗셈 테스트"""
        self.assertEqual(self.calc.divide(10, 2), 5)
        self.assertEqual(self.calc.divide(7, 2), 3.5)
        self.assertEqual(self.calc.divide(-6, 3), -2)
        self.assertEqual(self.calc.divide(0, 5), 0)
    
    def test_divide_by_zero(self):
        """0으로 나누기 테스트"""
        with self.assertRaises(ValueError):
            self.calc.divide(5, 0)
    
    def test_history(self):
        """계산 기록 테스트"""
        # 초기에는 기록이 비어있어야 함
        self.assertEqual(len(self.calc.get_history()), 0)
        
        # 계산 수행
        self.calc.add(1, 2)
        self.calc.subtract(5, 3)
        
        # 기록 확인
        history = self.calc.get_history()
        self.assertEqual(len(history), 2)
        self.assertIn("1 + 2 = 3", history)
        self.assertIn("5 - 3 = 2", history)
    
    def test_clear_history(self):
        """계산 기록 지우기 테스트"""
        # 계산 수행
        self.calc.add(1, 1)
        self.calc.multiply(2, 3)
        
        # 기록이 있는지 확인
        self.assertEqual(len(self.calc.get_history()), 2)
        
        # 기록 지우기
        self.calc.clear_history()
        
        # 기록이 비어있는지 확인
        self.assertEqual(len(self.calc.get_history()), 0)


def run_manual_tests():
    """수동 테스트 실행"""
    print("🧪 수동 테스트 시작")
    print("="*50)
    
    calc = Calculator()
    
    # 기본 연산 테스트
    print("1. 기본 연산 테스트:")
    print(f"   10 + 5 = {calc.add(10, 5)}")
    print(f"   10 - 5 = {calc.subtract(10, 5)}")
    print(f"   10 × 5 = {calc.multiply(10, 5)}")
    print(f"   10 ÷ 5 = {calc.divide(10, 5)}")
    
    # 소수점 연산 테스트
    print("\n2. 소수점 연산 테스트:")
    print(f"   3.14 + 2.86 = {calc.add(3.14, 2.86)}")
    print(f"   7.5 - 2.3 = {calc.subtract(7.5, 2.3)}")
    
    # 계산 기록 테스트
    print("\n3. 계산 기록 테스트:")
    history = calc.get_history()
    print(f"   총 {len(history)}개의 계산 기록:")
    for i, record in enumerate(history, 1):
        print(f"   {i}. {record}")
    
    # 0으로 나누기 테스트
    print("\n4. 오류 처리 테스트:")
    try:
        calc.divide(10, 0)
    except ValueError as e:
        print(f"   ✅ 0으로 나누기 오류 처리: {e}")
    
    print("\n✅ 수동 테스트 완료!")


if __name__ == "__main__":
    # 자동 테스트 실행
    print("🚀 자동 테스트 실행 중...")
    unittest.main(argv=[''], exit=False, verbosity=2)
    
    print("\n" + "="*50)
    
    # 수동 테스트 실행
    run_manual_tests()
