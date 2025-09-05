def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    
    Parameters:
    price (float): Original price of the item
    discount_percent (float): Discount percentage (0-100)
    
    Returns:
    float: Final price after discount (if applicable) or original price
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price


def main():
    try:
        
        original_price = float(input("Enter the original price of the item: "))
        discount_percentage = float(input("Enter the discount percentage: "))
        
     
        final_price = calculate_discount(original_price, discount_percentage)
        
        
        if discount_percentage >= 20:
            print(f"Original price: ${original_price:.2f}")
            print(f"Discount applied: {discount_percentage}%")
            print(f"Final price after discount: ${final_price:.2f}")
        else:
            print(f"No discount applied (discount was less than 20%)")
            print(f"Final price: ${final_price:.2f}")
            
    except ValueError:
        print("Error: Please enter valid numbers for price and discount percentage.")


if __name__ == "__main__":
    main()