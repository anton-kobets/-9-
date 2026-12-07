RATES_TO_UAH = {"UAH": 1.0, "USD": 41.5, "EUR": 45.0, "PLN": 10.3}


def validate_conversion(amount, rate, commission):
    if amount <= 0:
        raise ValueError("сума має бути додатною")
    if rate <= 0:
        raise ValueError("курс має бути додатним")
    if commission < 0 or commission >= 100:
        raise ValueError("комісія має бути в межах від 0 до 100 відсотків")


def convert(amount, rate, commission=0.0):
    validate_conversion(amount, rate, commission)
    return amount * rate * (1 - commission / 100)


def cross_rate(source, target, rates=RATES_TO_UAH):
    if source not in rates or target not in rates:
        raise ValueError("невідома валюта")
    return rates[source] / rates[target]


def run_tests():
    assert convert(100, 2.0) == 200
    assert convert(100, 2.0, commission=10) == 180
    assert convert(amount=50, rate=1.0, commission=0) == 50
    assert cross_rate("USD", "UAH") == 41.5
    assert cross_rate("UAH", "UAH") == 1.0
    for bad_call in (
        lambda: convert(0, 1.0),
        lambda: convert(-5, 1.0),
        lambda: convert(10, 0),
        lambda: convert(10, 1.0, 100),
        lambda: convert(10, 1.0, -1),
        lambda: cross_rate("USD", "XXX"),
    ):
        try:
            bad_call()
        except ValueError:
            continue
        raise AssertionError("очікувалась ValueError")


run_tests()
amount = float(input("Введіть суму: "))
source = input("Введіть вихідну валюту (UAH, USD, EUR, PLN): ").upper()
target = input("Введіть цільову валюту (UAH, USD, EUR, PLN): ").upper()
commission = float(input("Введіть комісію у відсотках: "))
try:
    rate = cross_rate(source, target)
    result = convert(amount, rate, commission)
except ValueError as error:
    print(f"Помилка: {error}")
else:
    print(f"Курс {source}/{target}: {rate:.4f}")
    print(f"{amount:.2f} {source} = {result:.2f} {target}")