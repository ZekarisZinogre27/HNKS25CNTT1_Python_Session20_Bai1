# Code cũ
"""
# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]

# Hàm xử lý dồn cục, đặt tên biến kém
def tinh_toan(ds):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for x in ds:
        n = x[0]
        k = x[1]
        d = x[2]
        a = x[3]
        
        # Ép kiểu và tính toán trực tiếp
        kda = (int(k) + int(a)) / int(d)
        print("Tuyển thủ", n, "có chỉ số KDA là:", kda)

# Chạy hệ thống
tinh_toan(data)
"""
#1. Chương trình in ra lỗi ZeroDivisionError: division by zero vì trong toán học và trong hầu hết các ngôn ngữ lập trình, phép chia cho số 0 là không hợp lệ.
#2. Màn hình Console sẽ in ra lỗi ValueError
# Vì Dữ liệu của tuyển thủ Chovy có số lần bị hạ gục là chữ "ba". Khi chương trình chạy đến dòng lệnh ép kiểu int(d) (tương đương int("ba")), hàm int() của Python không thể chuyển đổi một chuỗi ký tự chữ thành số nguyên được.
#3. Đánh giá: Các tên biến như ds, x, n, k, d, a vi phạm nghiêm trọng quy tắc Clean Code. Chúng quá ngắn, vô nghĩa và bắt người đọc phải căng não suy đoán, "mò" lại vị trí index (x[0], x[1]) mới hiểu được.
#4. Việc tách riêng công thức tính KDA mang lại những lợi ích như: Tái sử dụng, Dễ bảo trì và Dễ viết Unit Test

# Code mới
# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
tournament_stats = [
    ("Faker", "10", "2", "8"),       # Dữ liệu chuẩn
    ("ShowMaker", "15", "0", "10"),  # Deaths = 0 (Perfect Game)
    ("Chovy", "12", "ba", "5"),      # Dữ liệu lỗi chữ (ValueError)
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

def process_tournament_kda(player_data_list: list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player_record in player_data_list:
        player_name = player_record[0]
        
        try:
            kills = int(player_record[1])
            deaths = int(player_record[2])
            assists = int(player_record[3])
            
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda}")
            
        except ZeroDivisionError:
            print(f"{player_name}: KDA Hoàn hảo (Perfect Game)!")
            continue
            
        except ValueError:
            print(f"{player_name}: Lỗi dữ liệu không hợp lệ!")
            continue
    print("--- HOÀN TẤT ---")

process_tournament_kda(tournament_stats)