def calculate_total(invoice_text):
    word_lists = invoice_text.split('\n')
    subtotal = 0
    tax_rate = 1
    discount = 0
    for i in word_lists:
        if '@' in i:
            parts = i.split('x')
            item_part = parts[0].strip()
            price_part = parts[1].strip()
            items = item_part.split(' ')
            quantity = int(items[-1])
            price = float(price_part.replace('$', ''))
            subtotal += quantity * price
        elif 'TAX:' in i:
            i = i.strip()
            tax_rate += (float(i[5:-1])/100)
        elif 'DISCOUNT:' in i:
            i = i.strip()
            discount += float(i[11:])
    total = (subtotal - discount) * tax_rate
    return f"${total:.2f}"
        

invoice1 = """Laptop @ 1 x $1250.00
Mouse @ 2 x $25.50
TAX: 8%
DISCOUNT: $50.00"""
print(calculate_total(invoice1))

# Test Case 2: Invoice with no discount
invoice2 = """Book @ 3 x $15.00
Pen @ 10 x $1.50
TAX: 5%"""
print(calculate_total(invoice2))

# Test Case 3: Invoice with zero tax and a discount
invoice3 = """Monitor @ 1 x $300.00
Keyboard @ 1 x $75.00
DISCOUNT: $25.00
TAX: 0%"""
print(calculate_total(invoice3))