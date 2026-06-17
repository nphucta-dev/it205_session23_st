# module các chức năng về chiến đấu với quái vật
from utils.item_utils import find_player_by_id
import random

monsters = [
    {"name": "Bug Python", "damage": 20, "reward_gold": 100},
    {"name": "Import Error", "damage": 35, "reward_gold": 150},
    {"name": "Module Not Found", "damage": 50, "reward_gold": 250}
]


def fight_monster(records: list):
    #  Chiến đấu với quái vật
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

    # random quái vật
    random_monster = random.choice(monsters)

    monster_name = random_monster.get("name", "Unknown")
    monster_damage = random_monster.get("damage", 20)
    reward_gold = random_monster.get("reward_gold", 0)

    print(f">> Quái vật xuất hiện: {monster_name}")
    print(f">> {records[index]['name']} bị mất {monster_damage} HP.")
    # trừ máu theo damage
    records[index]['hp'] -= monster_damage
    if records[index]['hp'] <= 0:
        print(f"bạn đã thua quái vật {monster_name}")
        is_win = False
    else:
        is_win = True

    if is_win:
        print(f">> Chiến thắng! Bạn nhận được {reward_gold} vàng.")
        print(f">> HP còn lại: {records[index]['hp']}")
        records[index]['gold'] += reward_gold
