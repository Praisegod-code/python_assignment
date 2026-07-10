def calculate_total(*prices):
    """Return the sum of all item prices. Returns 0 if no prices are given."""
    return sum(prices)



def apply_discount(total, discount_percent=0):
    """Apply a discount to the total. Raises ValueError if discount is not between 0 and 100."""
    if discount_percent <0 or discount_percent>100:
        raise ValueError ('Discount must be between 0 to 100 %')
    return total*(100 - discount_percent)/100



def add_vat(price , vat_rate = 7.5):
    """Add VAT to a price and return the final amount rounded to 2 decimal places."""
    return round(price*(100 + vat_rate))/ 100

if __name__ == "__main__":
    
    prices = (1500, 2000, 3500, 800)
    total = calculate_total(*prices) #7800
    after_discount = apply_discount(total, 10) #7020.0
    final = add_vat(after_discount)


print(f'Total:${final}')


