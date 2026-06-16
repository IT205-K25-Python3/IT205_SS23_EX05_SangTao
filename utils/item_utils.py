# utils/item_utils.py
# Module chuẩn Python
import random

# Import nâng cao: import hàm cụ thể từ module trong cùng package
from utils.player_utils import find_player

# ---------- Dữ liệu cửa hàng ----------
shop_items = {
    "Potion": 50,
    "Iron Sword": 200,
    "Magic Book": 300,
    "Mana Stone": 150
}

rewards = ["Potion", "Iron Sword", "Magic Scroll", "100 Gold", "Mana Stone"]


def open_treasure_chest(records: list) -> None:
    """
    Chức năng 2: Mở rương báu ngẫu nhiên.

    Input:  records - danh sách người chơi
    Output: None (cập nhật trực tiếp dict người chơi, in kết quả ra màn hình)
    """
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    player_id = input("Nhập mã người chơi mở rương: ")
    index = find_player(records, player_id)

    if index == -1:
        print("Không tìm thấy người chơi!")
        return

    player = records[index]
    prize = random.choice(rewards)

    print(f">> Người chơi {player['name']} đã mở rương!")
    print(f">> Phần thưởng nhận được: {prize}")

    if prize == "100 Gold":
        player["gold"] += 100
        print(">> Đã cộng 100 vàng vào tài khoản.")
    else:
        player["inventory"].append(prize)
        print(f">> Đã thêm {prize} vào túi đồ.")


def buy_item(records: list) -> None:
    """
    Chức năng 3: Mua vật phẩm trong cửa hàng.

    Input:  records - danh sách người chơi
    Output: None (cập nhật trực tiếp dict người chơi, in kết quả ra màn hình)

    Pseudocode:
        1. Kiểm tra records rỗng → thông báo và return
        2. Hiển thị danh sách cửa hàng
        3. Nhập mã người chơi → tìm kiếm
        4. Nếu không tìm thấy → báo lỗi
        5. Nhập tên vật phẩm → kiểm tra tồn tại trong shop_items
        6. Nếu không tồn tại → báo lỗi
        7. So sánh gold người chơi với giá vật phẩm
        8. Nếu đủ vàng → trừ gold, thêm vật phẩm vào inventory
        9. Nếu không đủ → thông báo lỗi
    """
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    print("\n--- CỬA HÀNG ---")
    for item_name, price in shop_items.items():
        print(f"  {item_name}: {price} vàng")
    print("----------------")

    player_id = input("Nhập mã người chơi: ")
    index = find_player(records, player_id)

    if index == -1:
        print("Không tìm thấy người chơi!")
        return

    player = records[index]
    item_name = input("Nhập tên vật phẩm muốn mua: ").strip()

    if item_name not in shop_items:
        print("Vật phẩm không tồn tại trong cửa hàng!")
        return

    price = shop_items[item_name]

    if player["gold"] < price:
        print("Không đủ vàng để mua vật phẩm này!")
        return

    player["gold"] -= price
    player["inventory"].append(item_name)
    print(f">> Mua thành công {item_name}!")
    print(f">> Số vàng còn lại: {player['gold']}")
