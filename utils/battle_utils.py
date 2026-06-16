# utils/battle_utils.py
# Module chuẩn Python
import random

from utils.player_utils import find_player

monsters = [
    {"name": "Bug Python",       "damage": 20, "reward_gold": 100},
    {"name": "Import Error",     "damage": 35, "reward_gold": 150},
    {"name": "Module Not Found", "damage": 50, "reward_gold": 250},
]


def fight_monster(records: list) -> None:
    """
    Chức năng 4: Chiến đấu với quái vật.

    Input:  records - danh sách người chơi
    Output: None (cập nhật hp/gold người chơi, in kết quả ra màn hình)

    Pseudocode:
        1. Kiểm tra records rỗng → thông báo và return
        2. Nhập mã người chơi → tìm kiếm
        3. Nếu không tìm thấy → báo lỗi
        4. Kiểm tra hp <= 0 → người chơi đã gục, không cho chiến đấu
        5. Random chọn quái vật từ danh sách monsters
        6. Trừ damage vào hp người chơi
        7. Nếu hp > 0 sau khi bị đánh → thắng, cộng reward_gold
        8. Nếu hp <= 0 → thua, không nhận vàng
        9. In kết quả
    """
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    player_id = input("Nhập mã người chơi chiến đấu: ")
    index = find_player(records, player_id)

    if index == -1:
        print("Không tìm thấy người chơi!")
        return

    player = records[index]

    if player["hp"] <= 0:
        print("Người chơi đã gục ngã, không thể tiếp tục chiến đấu!")
        return

    monster = random.choice(monsters)
    print(f">> Quái vật xuất hiện: {monster['name']}")

    player["hp"] -= monster["damage"]
    print(f">> {player['name']} bị mất {monster['damage']} HP.")

    if player["hp"] > 0:
        player["gold"] += monster["reward_gold"]
        print(f">> Chiến thắng! Bạn nhận được {monster['reward_gold']} vàng.")
        print(f">> HP còn lại: {player['hp']}")
    else:
        print(">> Bạn đã bị đánh bại! Không nhận được vàng.")
        print(f">> HP còn lại: {player['hp']} (Đã gục ngã)")
