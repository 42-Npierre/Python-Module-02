def input_temperature(temp_str: str) -> int:
    tmp = int(temp_str)
    if (tmp > 40):
        raise Exception(f"Caught input_temperature error: {tmp}°C is too hot for plants (max 40°C)")
    if (tmp < 0):
        raise Exception(f"Caught input_temperature error: {tmp}°C is too cold for plants (min 0°C)")
    return (tmp)



def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()
    print("input date is '25'")
    try:
        temperature = input_temperature("25")
        print("Temperature is now 25°C")
    except:
        print("invalid literal for int() with base 10: 25")
    print()
    print("input date is 'abc'")
    try:
        temperature = input_temperature("abc")
        print("Temperature is now abc")
    except:
        print("invalid literal for int() with base 10: abc")
    print()
    print("input date is '100'")
    try:
        temperature = input_temperature("100")
        print("Temperature is now 100")
    except Exception as e:
        print(f"{e}")
    print()
    print("input date is '-50'")
    try:
        temperature = input_temperature("-50")
        print(f"Temperature is now -50")
    except Exception as e:
        print(f"{e}")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()

