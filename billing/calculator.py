from billing.slabs import get_slabs

def calculate_bill(units):
    if units < 0:
        raise ValueError("Units cannot be negative")

    remaining_units = units
    total_amount = 0.0

    for slab_units, rate in get_slabs():
        if remaining_units <= 0:
            break

        used_units = min(remaining_units, slab_units)
        total_amount += used_units * rate
        remaining_units -= used_units

    return total_amount
