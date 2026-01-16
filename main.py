
from billing.calculator import calculate_bill

def main():
    print("\n--- ELECTRICITY BILL CALCULATOR ---")
    try:
        units = float(input("Enter units consumed: "))
        amount = calculate_bill(units)
        print(f"Total Electricity Bill: ₹{amount:.2f}")
    except ValueError:
        print("Invalid input. Please enter numeric units.")

if __name__ == "__main__":
    main()
