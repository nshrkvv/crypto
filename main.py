import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import trapezoid

print("Завантаження даних Bitcoin\n")
btc_data = yf.download("BTC-USD", period="6mo", interval="1d")
btc_data.reset_index(inplace=True)
prices = btc_data["Close"]
derivative = np.gradient(prices)
btc_data["Derivative"] = derivative
integral_value = trapezoid(prices)

print("РЕЗУЛЬТАТИ\n")

print(f"Кількість днів для аналізу: {len(btc_data)}")

print(f"\nНакопичена зміна вартості:")
print(f"{integral_value:.2f}")
max_growth_index = btc_data["Derivative"].idxmax()
max_fall_index = btc_data["Derivative"].idxmin()

max_growth_day = btc_data.loc[max_growth_index]
max_fall_day = btc_data.loc[max_fall_index]

print("\nНайбільший ріст ціни:")

print(
    f"Дата: {max_growth_day['Date'].date()}\n"
    f"Ціна: {max_growth_day['Close']:.2f} USD\n"
    f"Похідна: {max_growth_day['Derivative']:.2f}"
)

print("\nНайбільше падіння ціни:")

print(
    f"Дата: {max_fall_day['Date'].date()}\n"
    f"Ціна: {max_fall_day['Close']:.2f} USD\n"
    f"Похідна: {max_fall_day['Derivative']:.2f}"
)
plt.figure(figsize=(14, 7))
plt.plot(
    btc_data["Date"],
    btc_data["Close"],
    label="Ціна Bitcoin"
)
plt.plot(
    btc_data["Date"],
    btc_data["Derivative"],
    label="Похідна"
)
plt.title("Аналіз волатильності Bitcoin")
plt.xlabel("Дата")
plt.ylabel("Значення")

import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import trapezoid

btc_data = yf.download("BTC-USD", period="6mo", interval="1d", auto_adjust=True)
if btc_data.empty:
    print("Помилка: Дані не завантажено. Перевірте з'єднання з інтернетом.")
else:
    prices = btc_data["Close"].values.flatten()
    derivative = np.gradient(prices)
    integral_value = trapezoid(prices)

    print("РЕЗУЛЬТАТИ\n")
    print(f"Кількість днів для аналізу: {len(prices)}")
    print(f"Накопичена зміна вартості (Інтеграл): {integral_value:.2f}")
    max_growth_idx = np.argmax(derivative)
    max_fall_idx = np.argmin(derivative)

    print(f"\nНайбільший ріст ціни (день {max_growth_idx}): {derivative[max_growth_idx]:.2f}")
    print(f"Найбільше падіння ціни (день {max_fall_idx}): {derivative[max_fall_idx]:.2f}")
    plt.figure(figsize=(12, 6))
    plt.plot(prices, label="Ціна BTC", color='blue')
    plt.plot(derivative, label="Похідна (швидкість)", color='red', alpha=0.6)
    plt.axhline(0, color='black', linestyle='--')
    plt.title("Аналіз BTC: Ціна та Похідна")
    plt.legend()
    plt.grid(True)
    plt.show()