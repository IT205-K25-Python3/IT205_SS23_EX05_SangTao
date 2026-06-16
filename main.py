# main.py — Điểm vào chương trình Rikkei Dungeon
# Chạy: python main.py (từ thư mục rikkei_dungeon/)

# Import nâng cao kiểu 1: import toàn bộ module
import sys

# Import nâng cao kiểu 2: import tên cụ thể từ package
from data.players import player_records

# Import nâng cao kiểu 3: import từ package (dùng __init__.py)
from utils import find_player, open_treasure_chest, buy_item, fight_monster
from reports import display_players, show_leaderboard, export_player_report


def show_menu() -> None:
    """In menu chính ra màn hình."""
    print("\n===== RIKKEI DUNGEON - PYTHON MODULE ADVENTURE =====")
    print(" 1. Hiển thị danh sách người chơi")
    print(" 2. Mở rương báu ngẫu nhiên")
    print(" 3. Mua vật phẩm trong cửa hàng")
    print(" 4. Chiến đấu với quái vật")
    print(" 5. Xem bảng xếp hạng người chơi")
    print(" 6. Xuất báo cáo chi tiết (tabulate)")
    print(" 7. Thoát chương trình")
    print("====================================================")


def main() -> None:
    """Hàm chính điều hướng menu bằng vòng lặp while True."""
    records = player_records  # Dùng chung 1 danh sách để các thao tác ảnh hưởng lẫn nhau

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-7): ").strip()

        if choice == "1":
            display_players(records)

        elif choice == "2":
            open_treasure_chest(records)

        elif choice == "3":
            buy_item(records)

        elif choice == "4":
            fight_monster(records)

        elif choice == "5":
            show_leaderboard(records)

        elif choice == "6":
            export_player_report(records)

        elif choice == "7":
            print("\nCảm ơn bạn đã tham gia Rikkei Dungeon!")
            sys.exit(0)

        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 7.")


if __name__ == "__main__":
    main()
