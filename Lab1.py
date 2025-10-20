while True:
    print("\n=== Kalkulator BMI ===")

    try:
        wzrost = float(input("Podaj swój wzrost w cm: "))
        masa = float(input("Podaj swoją masę ciała w kg: "))

        if wzrost <= 0 or masa <= 0:
            print("Wartości muszą być większe od zera!")
            continue

    except ValueError:
        print("Błąd: podaj poprawne wartości liczbowe!")
        continue

    bmi = masa / (wzrost / 100) ** 2
    bmi = round(bmi, 2)

    print(f"\nTwoje BMI wynosi: {bmi}")

    if bmi < 18.5:
        print("Masz niedowagę.")
    elif bmi < 25:
        print("Twoja waga jest prawidłowa.")
    elif bmi < 30:
        print("Masz nadwagę.")
    else:
        print("Masz otyłość.")

    ponownie = input("\nCzy chcesz obliczyć BMI dla kolejnej osoby? (t/n): ")
    if ponownie.lower() != "t":
        print("\nDziękujemy za skorzystanie z kalkulatora BMI!")
        break