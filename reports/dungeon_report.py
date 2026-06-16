# reports/dungeon_report.py
# Module chuẩn Python
import operator
import datetime

# Third-party module
from tabulate import tabulate


def _get_status(hp: int) -> str:
    """Trả về trạng thái người chơi dựa trên HP."""
    if hp <= 0:
        return "Đã gục ngã"
    elif hp < 50:
        return "Nguy hiểm"
    elif hp < 100:
        return "Ổn định"
    else:
        return "Sung sức"


def display_players(records: list) -> None:
    """
    Chức năng 1: Hiển thị danh sách người chơi.

    Input:  records - danh sách người chơi
    Output: None (in bảng ra màn hình)
    """
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    print("\n--- DANH SÁCH NGƯỜI CHƠI ---")
    for i, p in enumerate(records, start=1):
        status = _get_status(p["hp"])
        print(
            f"{i}. Mã: {p['player_id']} | Tên: {p['name']} | "
            f"HP: {p['hp']} | Mana: {p['mana']} | Gold: {p['gold']} | "
            f"Level: {p['level']} | Trạng thái: {status}"
        )
    print("-" * 30)


def show_leaderboard(records: list) -> None:
    """
    Chức năng 5: Xem bảng xếp hạng người chơi.
    Sắp xếp: level giảm dần → gold giảm dần → hp giảm dần.
    KHÔNG thay đổi thứ tự gốc của records.

    Input:  records - danh sách người chơi
    Output: None (in bảng xếp hạng ra màn hình)
    """
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    # Sử dụng module chuẩn operator.itemgetter, sorted() không thay đổi list gốc
    sorted_players = sorted(
        records,
        key=operator.itemgetter("level", "gold", "hp"),
        reverse=True
    )

    print("\n--- BẢNG XẾP HẠNG NGƯỜI CHƠI ---")
    for rank, p in enumerate(sorted_players, start=1):
        print(f"{rank}. {p['name']} | Level: {p['level']} | Gold: {p['gold']} | HP: {p['hp']}")
    print("-" * 32)


def export_player_report(records: list) -> None:
    """
    Xuất báo cáo chi tiết người chơi sử dụng third-party module tabulate.

    Input:  records - danh sách người chơi
    Output: None (in bảng đẹp ra màn hình kèm thời gian xuất báo cáo)
    """
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return

    headers = ["Mã", "Tên", "HP", "Mana", "Gold", "Level", "Trạng thái", "Túi đồ"]
    rows = []
    for p in records:
        status = _get_status(p["hp"])
        inventory_str = ", ".join(p["inventory"]) if p["inventory"] else "(trống)"
        rows.append([
            p["player_id"],
            p["name"],
            p["hp"],
            p["mana"],
            p["gold"],
            p["level"],
            status,
            inventory_str
        ])

    now = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    print(f"\n=== BÁO CÁO NGƯỜI CHƠI - {now} ===")
    print(tabulate(rows, headers=headers, tablefmt="fancy_grid"))
