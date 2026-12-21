def input_temperature(temp_str: str) -> int:
    return (int(temp_str))


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()
    print("input date is '25'")
    try:
        temperature = input_temperature("25")
        print(f"Temperature is now {temperature}°C")
    except:
        print("invalid literal for int() with base 10: 25")
    print()
    print("input date is 'abc'")
    try:
        temperature = input_temperature("abc")
        print(f"Temperature is now abc")
    except:
        print("invalid literal for int() with base 10: abc")
    print()
    print("All tests completed - program didn't crash!")
    

if __name__ == "__main__":
    test_temperature()

