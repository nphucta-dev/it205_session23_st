"""Module phụ trách xử lý và xuất các báo cáo, thống kê về người chơi trong Dungeon."""


def get_player_status(hp: int) -> str:
    """Xác định trạng thái của người chơi dựa trên chỉ số HP bằng Guard Clauses.

    Xóa bỏ hoàn toàn cấu trúc elif/else cồng kềnh nhằm tối ưu tốc độ đọc code.
    """
    if hp <= 0:
        return "Đã gục ngã"

    if hp < 50:
        return "Nguy hiểm"

    if hp < 100:
        return "Ổn định"

    # Nếu vượt qua tất cả các chốt chặn trên, mặc định hp >= 100
    return "Sung sức"


def display_players(records: list):
    """Hiển thị danh sách chi tiết toàn bộ người chơi kèm trạng thái sinh tồn thực tế."""
    # GUARD CLAUSE: Chặn trường hợp hệ thống chưa có người chơi nào nhập cuộc
    if not records:
        print("\n--- DANH SÁCH NGƯỜI CHƠI ---")
        print("Hiện tại chưa có người chơi nào tham gia sảnh chờ.")
        print("------------------------------")
        return

    print("\n--- DANH SÁCH NGƯỜI CHƠI ---")

    # Duyệt qua danh sách bằng hàm enumerate để lấy số thứ tự tự động tăng (bắt đầu từ 1)
    for index, player in enumerate(records, start=1):
        # Sử dụng phương thức .get() để lấy dữ liệu an toàn, tránh lỗi KeyError nếu khuyết trường
        player_id = player.get("player_id", "Unknown")
        name = player.get("name", "Ẩn danh")
        hp = player.get("hp", 0)
        mana = player.get("mana", 0)
        gold = player.get("gold", 0)
        level = player.get("level", 1)

        # Gọi hàm tiện ích để bóc tách trạng thái sức khỏe
        status = get_player_status(hp)

        # In chuỗi kết quả chuẩn xác theo format mẫu của đề bài
        print(
            f"{index}. Mã: {player_id} | Tên: {name} | "
            f"HP: {hp} | Mana: {mana} | Gold: {gold} | "
            f"Level: {level} | Trạng thái: {status}"
        )

    print("------------------------------")


"""Module phụ trách xử lý và xuất các báo cáo, bảng xếp hạng trong Dungeon."""


def show_leaderboard(records: list):
    """Hiển thị bảng xếp hạng người chơi theo độ ưu tiên: Level -> Gold -> HP.

    Đảm bảo giữ nguyên vẹn thứ tự của danh sách gốc.
    """
    # GUARD CLAUSE: Chặn trường hợp sảnh chờ trống, không có dữ liệu để xếp hạng
    if not records:
        print("\n--- BẢNG XẾP HẠNG NGƯỜI CHƠI ---")
        print("Chưa có dũng sĩ nào ghi danh trên bảng xếp hạng.")
        print("--------------------------------")
        return

    # SẮP XẾP NÂNG CAO:
    # - Hàm sorted() sẽ tạo ra một danh sách mới hoàn toàn, không đụng chạm danh sách gốc.
    # - lambda x: (x.get('level', 0), x.get('gold', 0), x.get('hp', 0)) định nghĩa các tiêu chí.
    # - Do Python mặc định sắp xếp từ nhỏ đến lớn, ta dùng reverse=True để đảo ngược lại (lớn đứng trước).
    ranked_players = sorted(
        records,
        key=lambda player: (
            player.get("level", 1),
            player.get("gold", 0),
            player.get("hp", 0)
        ),
        reverse=True
    )

    print("\n--- BẢNG XẾP HẠNG NGƯỜI CHƠI ---")

    # Duyệt qua danh sách đã sắp xếp để in kết quả chuẩn mẫu
    for index, player in enumerate(ranked_players, start=1):
        name = player.get("name", "Ẩn danh")
        level = player.get("level", 1)
        gold = player.get("gold", 0)
        hp = player.get("hp", 0)

        print(f"{index}. {name} | Level: {level} | Gold: {gold} | HP: {hp}")

    print("--------------------------------")
