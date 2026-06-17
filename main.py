"""Module quản lý giao diện điều hướng chính của Trò chơi Rikkei Dungeon."""
from data.players import player_records  # import data chính
from reports.dungeon_report import display_players, show_leaderboard
from utils.item_utils import open_treasure_chest, buy_item
from utils.battle_utils import fight_monster


def main():
    """Luồng điều hướng chính và hiển thị giao diện Menu Game liên tục."""
    while True:
        print("\n===== RIKKEI DUNGEON - PYTHON MODULE ADVENTURE =====")
        print("1. Hiển thị danh sách người chơi")
        print("2. Mở rương báu ngẫu nhiên")
        print("3. Mua vật phẩm trong cửa hàng")
        print("4. Chiến đấu với quái vật")
        print("5. Xem bảng xếp hạng người chơi")
        print("6. Thoát chương trình")
        print("====================================================")

        choice_str = input("Chọn chức năng (1-6): ").strip()

        # --- 1. GUARD CLAUSE: Chặn trường hợp người dùng bấm Enter để trống ---
        if not choice_str:
            print("[Lỗi]: Vui lòng không được để trống lựa chọn!")
            continue

        # --- 2. KHỐI TRY-EXCEPT THU HẸP TỐI ĐA ---
        # Chỉ tóm đúng duy nhất dòng ép kiểu dữ liệu để bẫy lỗi nhập chữ
        try:
            user_choice = int(choice_str)
            is_valid_format = True
        except ValueError:
            is_valid_format = False

        # --- 3. GUARD CLAUSE: Chặn trường hợp nhập ký tự hoặc chữ cái ---
        if not is_valid_format:
            print(
                "[Lỗi]: Định dạng không hợp lệ! Vui lòng chỉ nhập số nguyên từ 1 đến 6.")
            continue

        # --- 4. ĐIỀU HƯỚNG CHỨC NĂNG BẰNG MATCH-CASE (Không dùng else/elif) ---
        match user_choice:
            case 1:
                # Chức năng 1: Hiển thị danh sách người chơi
                if not player_records:
                    print("Hệ thống chưa có dữ liệu người chơi.")
                    continue

                display_players(player_records)
            case 2:
                # Chức năng 2: Mở rương báu ngẫu nhiên (Dùng thư viện random)
                if not player_records:
                    print("Hệ thống chưa có dữ liệu người chơi.")
                    continue
                open_treasure_chest(player_records)
            case 3:
                # Chức năng 3: Mua vật phẩm trong cửa hàng
                if not player_records:
                    print("Hệ thống chưa có dữ liệu người chơi.")
                    continue
                buy_item(player_records)

            case 4:
                # Chức năng 4: Chiến đấu với quái vật
                if not player_records:
                    print("Hệ thống chưa có dữ liệu người chơi.")
                    continue
                fight_monster(player_records)

            case 5:
                # Chức năng 5: Xem bảng xếp hạng người chơi
                if not player_records:
                    print("Hệ thống chưa có dữ liệu người chơi.")
                    continue
                show_leaderboard(player_records)

            case 6:
                print("\nCảm ơn bạn đã tham gia Rikkei Dungeon. Tạm biệt dũng sĩ!")
                break  # Bẻ gãy vòng lặp để thoát game an toàn

            case _:
                # Tấm lưới bảo vệ cuối cùng tóm toàn bộ các số nguyên nằm ngoài khoảng 1-6
                print(
                    "[Lỗi]: Lựa chọn không hợp lệ! Vui lòng nhập đúng số trong khoảng từ 1 đến 6.")


if __name__ == "__main__":
    main()
