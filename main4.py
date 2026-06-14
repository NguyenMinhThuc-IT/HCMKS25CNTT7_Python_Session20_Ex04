import logging

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    handlers=[
        logging.FileHandler("roster_app.log", encoding="utf-8")
    ]
)

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]

def calculate_actual_pay(player_dict):
    """Tính số lương thực nhận của một tuyển thủ dựa trên trạng thái thi đấu.

    Args:
        player_dict (dict): Dictionary chứa thông tin cá nhân của tuyển thủ.

    Returns:
        float: Số tiền lương thực nhận sau khi áp dụng quy tắc trạng thái.
    """
    salary = player_dict["salary"]
    status = player_dict.get("status", "Unknown")
    
    if status == "Active":
        return float(salary)
    elif status == "Benched":
        return float(salary) * 0.5
    else:
        return float(salary)

def display_roster(roster_list):
    """Hiển thị danh sách toàn bộ đội hình thi đấu hiện tại dạng bảng."""
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    if not roster_list:
        print("Đội hình hiện đang trống.")
        logging.info("Coach viewed an empty team roster.")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | Trạng thái")
    print("-" * 75)
    
    for player in roster_list:
        player_id = player.get("player_id", "Unknown")
        name = player.get("name", "Unknown")
        role = player.get("role", "Unknown")
        salary = player.get("salary", 0.0)
        status = player.get("status", "Unknown")
        
        display_name = name
        if status == "Benched":
            display_name = f"{name} [DỰ BỊ]"
            
        print(f"{player_id:<8} | {display_name:<20} | {role:<15} | {salary:,.1f} | {status}")
        
    logging.info("Coach viewed the team roster.")

def sign_player(roster_list):
    """Chiêu mộ một thành viên mới vào đội hình thi đấu giải."""
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    
    if not player_id:
        print("Mã tuyển thủ không được để trống.")
        return

    for player in roster_list:
        if player.get("player_id") == player_id:
            print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
            return

    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()
    
    while True:
        try:
            salary_input = input("Nhập mức lương hàng tháng: ").strip()
            salary = float(salary_input)
            if salary <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")

    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"Thành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list):
    """Cập nhật các thông số tài chính hoặc trạng thái thi đấu của một tuyển thủ."""
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    
    target_player = None
    for player in roster_list:
        if player.get("player_id") == player_id:
            target_player = player
            break
            
    if not target_player:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return

    print(f"\nTuyển thủ: {target_player['name']}")
    print(f"Vị trí: {target_player['role']}")
    print(f"Lương hiện tại: {target_player['salary']:,}")
    print(f"Trạng thái hiện tại: {target_player.get('status', 'Unknown')}\n")
    
    print("Bạn muốn cập nhật:\n1. Cập nhật lương\n2. Cập nhật trạng thái thi đấu")
    
    while True:
        choice = input("Chọn chức năng cập nhật (1-2): ").strip()
        if choice == "1":
            while True:
                try:
                    new_salary = float(input("Nhập mức lương mới: ").strip())
                    if new_salary <= 0:
                        print("Lương phải là số dương. Vui lòng nhập lại.")
                        continue
                    old_salary = target_player["salary"]
                    target_player["salary"] = new_salary
                    print(f"Thành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
                    logging.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")
                    return
                except ValueError:
                    print("Vui lòng nhập một số hợp lệ.")
        elif choice == "2":
            print("\nChọn trạng thái mới:\n1. Active\n2. Benched")
            while True:
                status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
                if status_choice == "1":
                    target_player["status"] = "Active"
                    break
                elif status_choice == "2":
                    target_player["status"] = "Benched"
                    break
                else:
                    print("Lựa chọn không hợp lệ.")
            print(f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
            logging.info(f"Updated player {player_id} status to {target_player['status']}")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn 1 hoặc 2.")

def generate_payroll_report(roster_list):
    """Tính toán tổng chi phí tiền lương ban tổ chức phải thanh toán trong tháng."""
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        logging.info("Generated monthly payroll report. Total: 0.0")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | Lương thực nhận")
    print("-" * 75)
    
    total_payroll = 0.0
    try:
        for player in roster_list:
            player_id = player["player_id"]
            name = player["name"]
            status = player.get("status", "Unknown")
            salary = player["salary"]
            
            actual_pay = calculate_actual_pay(player)
            total_payroll += actual_pay
            
            print(f"{player_id:<8} | {name:<15} | {status:<10} | {salary:<12,.1f} | {actual_pay:,.1f}")
            
        print("-" * 75)
        print(f"Tổng quỹ lương hàng tháng: {total_payroll:,}")
        logging.info(f"Generated monthly payroll report. Total: {total_payroll}")
    except KeyError as error:
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        print("-" * 75)
        print("Tổng quỹ lương hàng tháng: 0.0")
        logging.error(f"Missing key while generating payroll report: {error}")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_roster(roster)
        elif choice == "2":
            sign_player(roster)
        elif choice == "3":
            update_player_status(roster)
        elif choice == "4":
            generate_payroll_report(roster)
        elif choice == "5":
            print("Hệ thống đang đóng. Hẹn gặp lại huấn luyện viên!")
            logging.info("System closed down by user.")
            break
        else:
            print("Lựa chọn nằm ngoài phạm vi quy định! Vui lòng chọn từ 1 đến 5.")

if __name__ == "__main__":
    main()