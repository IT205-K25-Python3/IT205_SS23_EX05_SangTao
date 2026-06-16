# utils/player_utils.py
# Module chuẩn: không cần import thêm cho hàm này


def find_player(records: list, player_id: str) -> int:
    """
    Tìm kiếm người chơi theo player_id.

    Input:
        records   - danh sách dict người chơi
        player_id - mã người chơi (không phân biệt hoa/thường, có thể có khoảng trắng)

    Output:
        index (int) nếu tìm thấy, -1 nếu không tìm thấy

    Pseudocode:
        1. Chuẩn hóa player_id bằng strip() và upper()
        2. Duyệt qua danh sách records bằng enumerate
        3. So sánh player_id đã chuẩn hóa với mã trong từng dict
        4. Nếu khớp → trả về index
        5. Duyệt hết không thấy → trả về -1
    """
    normalized = player_id.strip().upper()
    for index, player in enumerate(records):
        if player["player_id"] == normalized:
            return index
    return -1
