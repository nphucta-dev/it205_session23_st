# module các hàm phụ trợ như check trùng, tìm kiếm id


# hàm tìm kiếm nhân vật theo id
def find_player_by_id(records: list, player_id: str) -> int:
    
    
    for index, record in enumerate(records):
        if record['player_id'] == player_id.strip().upper():
            return index
    
    # k thấy thì trả về -1
    return -1