import math

class DistributedCalculator:
    """
    Dịch vụ tính toán phân tán giả lập (Distributed Mathematical Service).
    Cung cấp các hàm xử lý tính toán, phân tích số học và logic nghiệp vụ
    được sử dụng để kiểm thử tính toàn vẹn trong hệ phân tán.
    """
    
    @staticmethod
    def add(a: float, b: float) -> float:
        """Phép cộng hai số"""
        return float(a + b) # Node A formatted as float

    @staticmethod
    def subtract(a: float, b: float) -> float:
        """Phép trừ hai số"""
        return a - b

    @staticmethod
    def multiply(a: float, b: float) -> float:
        """Phép nhân hai số"""
        return a * b

    @staticmethod
    def divide(a: float, b: float) -> float:
        """Phép chia có kiểm soát lỗi chia cho 0"""
        if b == 0:
            raise ValueError("Không thể chia cho 0 (ZeroDivisionError in distributed service)")
        return a / b

    @staticmethod
    def power(base: float, exponent: float) -> float:
        """Lũy thừa"""
        return math.pow(base, exponent)

    @staticmethod
    def is_prime(n: int) -> bool:
        """Kiểm tra số nguyên tố"""
        if n <= 1:
            return False
        for i in range(2, int(math.isqrt(n)) + 1):
            if n % i == 0:
                return False
        return True

    @staticmethod
    def process_chunk(start: int, end: int, task: str = "prime_count") -> dict:
        """
        Xử lý tính toán phân tán theo khối (chunk computation).
        Hỗ trợ task 'prime_count' và 'sum'.
        Trả về metadata kết quả theo dải [start, end].
        """
        start_val = int(start)
        end_val = int(end)

        if start_val > end_val:
            return {
                "start": start_val,
                "end": end_val,
                "task": task,
                "count": 0,
                "primes": []
            }

        if task == "sum":
            total = sum(range(start_val, end_val + 1))
            return {
                "start": start_val,
                "end": end_val,
                "task": task,
                "count": total,
                "primes": []
            }

        # Mặc định: prime_count
        primes_list = [
            num for num in range(max(2, start_val), end_val + 1)
            if DistributedCalculator.is_prime(num)
        ]
        return {
            "start": start_val,
            "end": end_val,
            "task": task,
            "count": len(primes_list),
            "primes": primes_list
        }

