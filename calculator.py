#!/usr/bin/env python3
"""
Simple Calculator Program
기본 사칙연산을 지원하는 계산기 프로그램
"""

class Calculator:
    """계산기 클래스 - 기본 사칙연산 기능 제공"""
    
    def __init__(self):
        """계산기 초기화"""
        self.history = []  # 계산 기록 저장
    
    def add(self, a: float, b: float) -> float:
        """덧셈 연산"""
        result = a + b
        self._add_to_history(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a: float, b: float) -> float:
        """뺄셈 연산"""
        result = a - b
        self._add_to_history(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a: float, b: float) -> float:
        """곱셈 연산"""
        result = a * b
        self._add_to_history(f"{a} × {b} = {result}")
        return result
    
    def divide(self, a: float, b: float) -> float:
        """나눗셈 연산 (0으로 나누기 방지)"""
        if b == 0:
            raise ValueError("0으로 나눌 수 없습니다!")
        result = a / b
        self._add_to_history(f"{a} ÷ {b} = {result}")
        return result
    
    def _add_to_history(self, calculation: str):
        """계산 기록에 추가"""
        self.history.append(calculation)
    
    def get_history(self) -> list:
        """계산 기록 반환"""
        return self.history.copy()
    
    def clear_history(self):
        """계산 기록 초기화"""
        self.history.clear()


def get_number_input(prompt: str) -> float:
    """사용자로부터 숫자 입력 받기 (검증 포함)"""
    while True:
        try:
            value = input(prompt)
            return float(value)
        except ValueError:
            print("❌ 올바른 숫자를 입력해주세요!")


def display_menu():
    """메뉴 화면 출력"""
    print("\n" + "="*40)
    print("🧮 계산기 프로그램")
    print("="*40)
    print("1. 덧셈 (+)")
    print("2. 뺄셈 (-)")
    print("3. 곱셈 (×)")
    print("4. 나눗셈 (÷)")
    print("5. 계산 기록 보기")
    print("6. 계산 기록 지우기")
    print("0. 종료")
    print("="*40)


def main():
    """메인 프로그램 실행"""
    calc = Calculator()
    
    print("🎉 계산기 프로그램에 오신 것을 환영합니다!")
    
    while True:
        display_menu()
        
        try:
            choice = input("선택하세요 (0-6): ").strip()
            
            if choice == "0":
                print("👋 계산기를 종료합니다. 감사합니다!")
                break
            
            elif choice == "1":  # 덧셈
                print("\n➕ 덧셈 연산")
                a = get_number_input("첫 번째 숫자: ")
                b = get_number_input("두 번째 숫자: ")
                result = calc.add(a, b)
                print(f"결과: {result}")
            
            elif choice == "2":  # 뺄셈
                print("\n➖ 뺄셈 연산")
                a = get_number_input("첫 번째 숫자: ")
                b = get_number_input("두 번째 숫자: ")
                result = calc.subtract(a, b)
                print(f"결과: {result}")
            
            elif choice == "3":  # 곱셈
                print("\n✖️ 곱셈 연산")
                a = get_number_input("첫 번째 숫자: ")
                b = get_number_input("두 번째 숫자: ")
                result = calc.multiply(a, b)
                print(f"결과: {result}")
            
            elif choice == "4":  # 나눗셈
                print("\n➗ 나눗셈 연산")
                a = get_number_input("첫 번째 숫자: ")
                b = get_number_input("두 번째 숫자: ")
                try:
                    result = calc.divide(a, b)
                    print(f"결과: {result}")
                except ValueError as e:
                    print(f"❌ 오류: {e}")
            
            elif choice == "5":  # 계산 기록 보기
                print("\n📋 계산 기록")
                history = calc.get_history()
                if not history:
                    print("계산 기록이 없습니다.")
                else:
                    for i, calc_record in enumerate(history, 1):
                        print(f"{i}. {calc_record}")
            
            elif choice == "6":  # 계산 기록 지우기
                calc.clear_history()
                print("✅ 계산 기록이 지워졌습니다.")
            
            else:
                print("❌ 올바른 메뉴 번호를 선택해주세요!")
        
        except KeyboardInterrupt:
            print("\n\n👋 프로그램이 중단되었습니다. 감사합니다!")
            break
        except Exception as e:
            print(f"❌ 예상치 못한 오류가 발생했습니다: {e}")


if __name__ == "__main__":
    main()
