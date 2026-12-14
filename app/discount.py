def final_price(amount: int) -> int:
    """Возвращает сумму заказа со скидкой в целых рублях."""
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть положительной")
    if amount >= 6000:
        # целочисленное деление округляет вниз без погрешностей float
        return amount * 95 // 100
    return amount
