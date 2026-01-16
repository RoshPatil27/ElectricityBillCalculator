def get_slabs():
    """
    Slab Rates (example):
    0–100 units   : ₹1.50 per unit
    101–200 units : ₹2.50 per unit
    201–300 units : ₹4.00 per unit
    Above 300     : ₹5.00 per unit
    """
    return [
        (100, 1.50),
        (100, 2.50),
        (100, 4.00),
        (float("inf"), 5.00)
    ]
