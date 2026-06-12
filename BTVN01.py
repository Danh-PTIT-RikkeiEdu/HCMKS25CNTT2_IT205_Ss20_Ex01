# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
player_stats_list = [
    ("Faker",     "10", "2",  "8"),   # Dữ liệu bình thường
    ("ShowMaker", "15", "0",  "10"),  # Deaths = 0 → KDA hoàn hảo
    ("Chovy",     "12", "ba", "5")    # Lỗi API: "ba" thay vì số
]


def calculate_kda(kills: float, deaths: float, assists: float) -> float:
    """Tính chỉ số KDA theo công thức chuẩn: (Kills + Assists) / Deaths."""
    return (kills + assists) / deaths  # Tách hàm riêng → chỉ sửa 1 chỗ nếu công thức thay đổi (DRY)


def display_kda_rankings(player_stats_list: list) -> None:
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player_record in player_stats_list:
        # ds→player_stats_list, x→player_record, n→player_name, k→kills_str, d→deaths_str, a→assists_str: tên rõ nghĩa, tự giải thích
        player_name = player_record[0]
        kills_str   = player_record[1]
        deaths_str  = player_record[2]
        assists_str = player_record[3]

        try:
            kills   = int(kills_str)
            deaths  = int(deaths_str)
            assists = int(assists_str)

            kda = calculate_kda(kills, deaths, assists)
            print(f"{player_name}: KDA = {kda:.2f}")

        except ZeroDivisionError:
            # int("0")=0 → (kills+assists)/0 → Python ném ZeroDivisionError, chương trình sập
            print(f"{player_name}: KDA Hoàn hảo (Perfect Game)!")

        except ValueError:
            # int("ba") thất bại → Python ném ValueError vì "ba" không chuyển được thành số
            print(f"{player_name}: Lỗi dữ liệu không hợp lệ!")


# Chạy hệ thống
display_kda_rankings(player_stats_list)