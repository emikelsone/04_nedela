import sys
from storage import load_list, save_list


def add_item(name, price):
    items = load_list()
    items.append({"name": name, "price": float(price)})
    save_list(items)
    print(f"✓ Pievienots: {name} ({price} EUR)")


def list_items():
    items = load_list()
    print("Iepirkumu saraksts:")
    for i, item in enumerate(items, 1):
        print(f"{i}. {item['name']} — {item['price']} EUR")


def total():
    items = load_list()
    total = 0
    for item in items:
        total += item["price"]
    print(f"Kopā: {round(total, 2)} EUR")


def clear():
    save_list([])
    print("Saraksts notīrīts.")


if __name__ == "__main__":
    command = sys.argv[1]

    if command == "add":
        add_item(sys.argv[2], sys.argv[3])
    elif command == "list":
        list_items()
    elif command == "total":
        total()
    elif command == "clear":
        clear()