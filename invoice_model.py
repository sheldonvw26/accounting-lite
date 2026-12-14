invoice = {
    "company_name": "Vision Embroidery",
    "customer_name": "Dischem",
    "invoice_number": "INV0012345",
    "date": "2026/12/09",
    "items": [
        {
        "description": "Backpack",
        "quantity": 10,
        "price": 215.37
    },
    {
        "description": "Cap",
        "quantity": 5,
        "price": 99.99
    }       
    ]

}

#grand_total = 0

#for item in invoice["items"]:

#    exclusive = item["quantity"] * item["price"]
#    vat = round(exclusive * 0.15, 2)
#    inclusive = exclusive + vat

#    print(f'{item["description"]}')
#    print(f'Exclusive: R{exclusive:.2f}')
#    print(f'Vat: R{vat:.2f}')
#    print(f'Inclusive: R{inclusive:.2f}')
#    print()
          
          

    #grand_total += line_inclustotal

#print(f'\nGrand Total: R{grand_total: .2f}')
