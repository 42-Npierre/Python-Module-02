def input_temperature(temp_str: str) -> int:
    tmp = int(temp_str)
    if (tmp > 40):
        raise ValueError(f"Caught input_temperature error: {tmp}°C"
                         f" is too hot for plants (max 40°C)")
    if (tmp < 0):
        raise ValueError(f"Caught input_temperature error: {tmp}°C"
                         f" is too cold for plants (min 0°C)")
    return (tmp)


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()
    print("input date is '25'")
    try:
        temperature = input_temperature("25")
        print(f"Temperature is now {temperature}°C")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")
    print()
    print("input date is 'abc'")
    try:
        temperature = input_temperature("abc")
        print(f"Temperature is now {temperature}°C")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")
    print()
    print("input date is '100'")
    try:
        temperature = input_temperature("100")
        print("Temperature is now 100")
    except ValueError as error:
        print(error)
    print()
    print("input date is '-50'")
    try:
        temperature = input_temperature("-50")
        print("Temperature is now -50")
    except ValueError as error:
        print(error)
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
