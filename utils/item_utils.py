# module xử lý các vật phẩm cho game
import random



def find_player_by_id(records: list, player_id: str) -> int:

    for index, record in enumerate(records):
        if record['player_id'] == player_id.strip().upper():
            return index

    # k thấy thì trả về -1
    return -1


# chức năng mở rương báu nhận item ngẫu nhiên


def open_treasure_chest(records: list):
    rewards = ["Potion", "Iron Sword",
               "Magic Scroll", "100 Gold", "Mana Stone"]

    while True:
        player_id = input("Nhập mã người chơi mở rương: ").strip().upper()
        index = find_player_by_id(records, player_id)

        if not player_id:
            print("k được để trống!")
            continue

        if index == -1:
            print(f"Không tìm thấy id: {player_id}")
            return
        break

    random_item = random.choice(rewards)

    # nếu là gold thì cộng thêm tiền cho nhân vật
    if random_item.strip().lower() == "100 gold":
        records[index]['gold'] += 100
    else:
        records[index]['inventory'].append(random_item)

    print(f"> Người chơi {records[index]['name']} đã mở rương!")
    print(f">> Phần thưởng nhận được: {random_item}")
    print(f">> Đã thêm {random_item} vào túi đồ.")


# chức năng mua sản phẩm thực tế
def buy_item(records: list):
    # danh sách sản phẩm
    shop_items = {
        "Potion": 50,
        "Iron Sword": 200,
        "Magic Book": 300,
        "Mana Stone": 150
    }

    print("""--- MENU SẢN PHẨM ---
"Potion": 50,
"Iron Sword": 200,
"Magic Book": 300,
"Mana Stone": 150""")

    while True:
        player_id = input("Nhập mã người chơi: ").strip().upper()
        index = find_player_by_id(records, player_id)

        if not player_id:
            print("k được để trống!")
            continue

        if index == -1:
            print(f"Không tìm thấy id: {player_id}")
            return
        break

    # nhập sản phẩm muốn mua
    while True:
        buy_item = input("Nhập tên vật phẩm muốn mua: ").strip().title()

        if not buy_item:
            print("Không được để trống!")
            continue
        if buy_item not in ["Potion", "Iron Sword", "Magic Book", "Mana Stone"]:
            print("Sản phẩm không tồn tại!!")
            return
        break

    get_item_price = shop_items.get(buy_item, 0)

    # logic xử lí khâu cuối
    if records[index]['gold'] < get_item_price:
        print("Người chơi không đủ số dư!")
        return

    # đủ tiền mua thì trừ và thêm sản phẩm vào inventory
    records[index]['gold'] -= get_item_price
    records[index]['inventory'].append(buy_item)

    print(f">> Mua thành công {buy_item}!")
    print(f">> Số vàng còn lại: {records[index]['gold']}")
