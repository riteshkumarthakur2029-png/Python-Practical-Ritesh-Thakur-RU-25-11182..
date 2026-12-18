"""Reusable billing calculation functions."""

def calculate_discount(subtotal):
    if subtotal >= 5000:
        return subtotal * 0.15
    if subtotal >= 2500:
        return subtotal * 0.10
    if subtotal >= 1000:
        return subtotal * 0.05
    return 0.0

def calculate_gst(amount, rate=0.18):
    return amount * rate

def round_grand_total(amount):
    return round(amount, 2)
