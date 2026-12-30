# BolBill: an AI cashier for local shops

A customer speaks or types an order in Hindi or English. BolBill reads it, prepares the bill, takes the delivery address and sends the order to the staff.

© 2026 Ranveer. All rights reserved. No copying or reuse without written permission.

## What was used
| Area | Tools |
|---|---|
| Language and server | Python, FastAPI, Uvicorn, Pydantic |
| AI order reading | Qwen 2.5 (3B) model running locally in Ollama |
| Voice | The browser's speech recognition |
| Pages | HTML, CSS, JavaScript |
| Storage | SQLite and text files |
| Phone access | ngrok and a QR code |
| Development | VS Code and Terminal on macOS |

## Features
**Customers**
- Voice or typed ordering, and ordering from a phone by QR code
- Itemised bill and total, confirmed by the customer
- Asks which one when a word matches several products
- Own account with login and logout
- Delivery address, Call staff button and complaint box
- My messages page showing staff replies

**Staff**
- Password-protected list of orders to pack
- Shipping list and a record of shipped orders
- Complaints page with replies and Marked as read
- Change password or username, and add staff accounts

**Security**
- Passwords stored scrambled (salted PBKDF2)
- Temporary lock after repeated wrong passwords
- Private files restricted to the computer's owner account

## Limitations
- Prices are sample values, not a real shop's price list.
- Packed items are ordered by packet, not by gram.
- No online payment or stock tracking.
- No customer password reset.
- Voice needs a supported browser and an internet connection.

## Items on sale (prices in ₹)
**Per kg:** Sugar 60, Jaggery 60, Atta 39, Besan 100, Maida 45, Rice 48, Basmati rice 120, Poha 70, Suji 50, Dalia 60, Sabudana 100, Makki atta 50

**Pulses, per kg:** Toor dal 136, Moong dal 115, Chana dal 97, Urad dal 127, Masoor dal 90, Rajma 140, Kabuli chana 130, Kala chana 90, Lobia 120, Peanuts 140

**Vegetables and fruit:** Onion 35/kg, Potato 25/kg, Tomato 40/kg, Garlic 200/kg, Ginger 120/kg, Green chilli 80/kg, Apple 150/kg, Banana 60/dozen, Lemon 5 each

**Oils and ghee:** Mustard oil 1L 226, Refined oil 1L 150, Sunflower oil 1L 190, Soya oil 1L 170, Groundnut oil 1L 213, Vanaspati 1L 165, Coconut oil 500ml 220, Desi ghee 500ml 340

**Dairy and bakery:** Milk 500ml 33, Paneer 200g 90, Curd 400g 40, Buttermilk 500ml 20, Butter 100g 62, Cheese slices 200g 150, Eggs 8 each, Bread 40, Rusk 40

**Salt and spices:** Salt 1kg 28, Rock salt 1kg 80, Haldi 100g 35, Red chilli 100g 45, Jeera 100g 50, Dhaniya powder 100g 30, Garam masala 100g 90, Black pepper 100g 110, Cardamom 50g 180, Cloves 50g 70, Cinnamon 50g 40, Mustard seeds 100g 25, Ajwain 100g 40, Hing 50g 80, Chaat masala 45

**Food and drinks:** Tea 250g 130, Coffee 50g 110, Maggi 70g 15, Noodles 30, Pasta 500g 70, Vermicelli 400g 45, Oats 500g 100, Cornflakes 500g 200, Biscuits 10, Namkeen 400g 100, Chips 20, Chocolate 20, Cold drink 750ml 45, Juice 1L 110, Water 1L 20

**Sauces and spreads:** Tomato ketchup 500g 120, Jam 500g 170, Honey 250g 130, Pickle 500g 130, Vinegar 45, Soy sauce 60

**Dry fruit, 250g:** Almonds 260, Cashews 280, Raisins 130

**Household and care:** Surf Excel 500g 75, Surf Excel 1kg 140, Detergent bar 10, Dishwash bar 10, Floor cleaner 1L 180, Toilet cleaner 500ml 100, Bath soap 40, Toothpaste 100g 65, Toothbrush 30, Shampoo sachet 3, Hair oil 200ml 110, Sanitary pads 45, Diapers 199, Matchbox 2, Agarbatti 20, Candles 30
