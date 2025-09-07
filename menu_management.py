def add_item(menu, item):
    if item not in menu:
        menu.append(item)
    return menu

def remove_item(menu, item):
    if item in menu:
        menu.remove(item)
    return menu

def check_item(menu, item):
    return item in menu

initial_menu = ["Pizza", "Burger", "Pasta", "Salad"]
initial_menu = add_item(initial_menu, "Tacos")
initial_menu = remove_item(initial_menu, "Salad")
print("Updated menu:", initial_menu)
print("Availability:", "Pizza is available" if check_item(initial_menu, "Pizza") else "Pizza is not available")
