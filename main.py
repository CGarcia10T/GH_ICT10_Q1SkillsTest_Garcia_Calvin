from pyscript import document

def order_food(e):
    order_summary = document.getElementById("order-summary")
    order_summary.innerHTML = ""

    name = document.getElementById("fullname").value.strip()
    address = document.getElementById("address").value.strip()
    number = document.getElementById("phone-number").value.strip()

    if not name or not address or not number:
        order_summary.innerHTML = "Please fill in all fields before placing your order."
        return

    checkboxes = document.querySelectorAll("form input[type='checkbox']")
    subtotal = 0.0

    for checkbox in checkboxes:
        if checkbox.checked:
            price = float(checkbox.getAttribute("data-price"))
            subtotal += price

    if subtotal == 0:
        order_summary.innerHTML = "Please select at least one item."
        return

    summary_message = f"""Order for:  {name}
    Address:    {address}
    Number:     {number}
    Subtotal: ₱{subtotal}
    """

    order_summary.innerText = summary_message

