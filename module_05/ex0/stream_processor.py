from abc import ABC, abstractmethod
from typing import Any, List, Dict, Union, Optional


class DataProcessor(ABC):

    @abstractmethod
    def process(self, data: Any) -> str:
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        print("Initializing Numeric Processor...")

    def validate(self, data: Any) -> bool:
        if not isinstance(data, bool) and isinstance(data, (int, float)):
            return True
        elif isinstance(data, list) and len(data) > 0:
            for i in data:
                if isinstance(i, bool) or not isinstance(i, (float, int)):
                    return False
            return True
        else:
            return False

    def process(self, data: Any) -> str:
        if not self.validate(data):
            raise ValueError("The Data Not Valid\n")
        else:
            _sum = 0
            if isinstance(data, (int, float)):
                _sum: Union[float, int] = data
                _len: int = 1
            else:
                _len = len(data)
                for i in data:
                    _sum = _sum + i
            output = f"Processed {_len} numeric values, sum={_sum}, " + \
                f"avg={_sum / _len}\n"
            return output

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        print("Initializing Text Processor...")

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        return False

    def process(self, data: Any) -> str:
        if not self.validate(data):
            raise ValueError("The Data Not Valid\n")
        else:
            words = data.split()
            words_count = len(words)
            char_count = sum(len(word) for word in words) + words_count - 1
            output = f"Processed text: {char_count} characters, " + \
                f"{words_count} words\n"
            return output

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        print("Initializing Log Processor...")

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            parts = data.split(":")
            return len(parts) == 2 and parts[0] != "" and parts[1] != ""
        return False

    def process(self, data: Any) -> str:
        if not self.validate(data):
            raise ValueError("The Data Not Valid\n")
        else:
            error_type, message = data.split(':', 1)
            if error_type.lower() == 'info':
                tag = 'INFO'
            elif error_type.lower() == 'error':
                tag = 'ALERT'
            else:
                tag = error_type.upper()
            output = f"[{tag}] {error_type.upper()} level detected:{message}\n"
            return output

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


def main() -> None:
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")
    try:
        num = NumericProcessor()
        data: List[Union[int, float]] | Union[float, int] = [1, 2, 3, 4, 5]
        print(f"Processing data: {data}")
        output = num.process(data)
        print("Validation: Numeric data verified")
        print(num.format_output(output))
    except Exception as e:
        print(f"{e.__class__.__name__}: {e}")

    try:
        text = TextProcessor()
        data = "Hello Nexus World"
        print(f'Processing data: "{data}"')
        output = text.process(data)
        print("Validation: Text data verified")
        print(text.format_output(output))
    except Exception as e:
        print(f"{e.__class__.__name__}: {e}")

    try:
        log = LogProcessor()
        data = "Error: Connection timeout"
        print(f'Processing data: "{data}"')
        output = log.process(data)
        print("Validation: Log entry verified")
        print(log.format_output(output))
    except Exception as e:
        print(f"{e.__class__.__name__}: {e}")

    try:
        print("=== Polymorphic Processing Demo ===")
        print("Processing multiple data types through same interface...")
        processors: Optional[List] = [
            num,
            text,
            log
        ]
        data: Dict = {
            0: [1, 2, 3],
            1: "word wordddd ",
            2: "INFO: System ready"
        }
        for i, p in enumerate(processors):
            output = p.process(data[i])
            print(f"Result: {i + 1} {output}", end="")
        print("\nFoundation systems online. Nexus ready for advanced streams.")
    except Exception as e:
        print(f"{e.__class__.__name__}: {e}")


if __name__ == '__main__':
    main()
