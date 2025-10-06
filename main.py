from pyscript import document

def create_order(e):
    name = document.getElementById("name").value
    hows = document.getElementById("hows").value
    numb = document.getElementById("numb").value

    if not name or not hows or not numb: #to check is theres no input
        document.getElementById("ofOrder").innerText = "Fill in all the details"
        return

    items = [ #menu
        {"id":"americano","name":"Americano","price":190},
        {"id":"espresso","name":"Espresso","price":200},
        {"id":"cappuccino","name":"Cappuccino","price":190},
        {"id":"latte","name":"Latte","price":180},
        {"id":"macchiato","name":"Macchiato","price":200}
    ]
#computation
    total = 0 
    selected_items = []

    for item in items: 
        checkbox = document.getElementById(item["id"])
        if checkbox.checked:
            total += item["price"]
            selected_items.append(item["name"])

    if not selected_items: #to check if theres no items selected
        document.getElementById("ofOrder").innerText = "Fill in all the details"
        return
    
    summary = f""" 
    Order for: {name}
    Address: {hows}
    Contact: {numb}

    Items ordered:
    """ #summary of the order

    for item in selected_items:
        summary += f"- {item}\n"

    summary += f"\nTotal: ₱{total}"

    document.getElementById("ofOrder").innerText = summary