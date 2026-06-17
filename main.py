import re

# ==========================================
# (1) PHÂN TÍCH THIẾT KẾ
# ==========================================

# Câu 1:
# point_value_vnd là Class Attribute vì đây là quy định chung của toàn hệ thống.
# Nếu khai báo trong __init__ thì mỗi object sẽ có một tỷ giá riêng.
# Khi cập nhật tỷ giá ở chức năng 5 phải sửa từng object, dễ gây sai lệch dữ liệu.

# Câu 2:
# is_valid_card_id() nên dùng @staticmethod vì không sử dụng self hoặc cls.
# Không cần tạo object trước vẫn có thể kiểm tra:
# MemberCard.is_valid_card_id("RC01")

# Câu 3:
# __points giúp đóng gói dữ liệu, ngăn việc sửa điểm trực tiếp:
# card.points = 1000 hoặc card.__points = -50
# Điểm chỉ được thay đổi thông qua earn_points() và redeem_points().


# ==========================================
# CLASS MEMBER CARD
# ==========================================

class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"

    # ---------- GETTER ----------

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    # ---------- STATIC METHOD ----------

    @staticmethod
    def is_valid_card_id(card_id):
        return bool(re.fullmatch(r"RC\d{2}", card_id))

    # ---------- INSTANCE METHOD ----------

    def earn_points(self, bill_amount):
        earned_points = bill_amount // 10000

        old_tier = self.__tier

        self.__points += earned_points

        if self.__points >= 100:
            self.__tier = "VIP"

        upgraded = (
            old_tier == "Standard"
            and self.__tier == "VIP"
        )

        return earned_points, upgraded

    def redeem_points(self, points_to_use):

        if points_to_use <= 0:
            return False, 0

        if points_to_use > self.__points:
            return False, 0

        self.__points -= points_to_use

        discount = (
            points_to_use *
            MemberCard.point_value_vnd
        )

        return True, discount

    # ---------- CLASS METHOD ----------

    @classmethod
    def update_point_value(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value


# ==========================================
# DATABASE
# ==========================================

cards_database = []

card1 = MemberCard("RC01", "Nguyen Van A")
card1._MemberCard__points = 150
card1._MemberCard__tier = "VIP"

card2 = MemberCard("RC02", "Tran Thi B")
card2._MemberCard__points = 20

cards_database.extend([card1, card2])


# ==========================================
# HELPER
# ==========================================

def find_card(card_id):
    for card in cards_database:
        if card.card_id == card_id:
            return card
    return None


# ==========================================
# MAIN PROGRAM
# ==========================================

while True:

    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
    print("6. Thoát chương trình")
    print("================================================")

    choice = input("Chọn chức năng (1-6): ").strip()

    match choice:

        # ==================================
        # 1. DANH SÁCH THẺ
        # ==================================

        case "1":

            print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")

            if not cards_database:
                print("Chưa có dữ liệu.")
                continue

            for index, card in enumerate(cards_database, start=1):
                print(
                    f"{index}. "
                    f"Mã: {card.card_id} | "
                    f"Tên: {card.name:<20} | "
                    f"Điểm: {card.points:<3} | "
                    f"Hạng: {card.tier}"
                )

        # ==================================
        # 2. ĐĂNG KÝ THẺ
        # ==================================

        case "2":

            print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

            card_id = input("Nhập mã thẻ: ").strip()

            if find_card(card_id):
                print("\nMã thẻ đã tồn tại trong hệ thống!")
                print("Vui lòng kiểm tra lại.")
                continue

            if not MemberCard.is_valid_card_id(card_id):
                print("\nMã thẻ không hợp lệ!")
                print("Ví dụ hợp lệ: RC01, RC99")
                continue

            name = input("Nhập tên khách hàng: ").strip()

            new_card = MemberCard(card_id, name)

            cards_database.append(new_card)

            print("\nĐăng ký thẻ thành viên thành công!")
            print(f"Mã thẻ: {new_card.card_id}")
            print(f"Tên khách hàng: {new_card.name}")
            print(f"Điểm ban đầu: {new_card.points}")
            print(f"Hạng thẻ: {new_card.tier}")

        # ==================================
        # 3. TÍCH ĐIỂM
        # ==================================

        case "3":

            print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

            card_id = input("Nhập mã thẻ: ").strip()

            card = find_card(card_id)

            if not card:
                print("Không tìm thấy thẻ!")
                continue

            try:
                bill_amount = int(
                    input("Nhập tổng tiền hóa đơn: ")
                )

                if bill_amount <= 0:
                    raise ValueError

            except ValueError:
                print("Hóa đơn không hợp lệ!")
                continue

            earned, upgraded = card.earn_points(bill_amount)

            print(f"\nKhách hàng: {card.name}")
            print(f"Hóa đơn: {bill_amount:,} VNĐ")
            print(f"Số điểm được tích: {earned}")
            print(f"Tổng điểm hiện tại: {card.points}")

            if upgraded:
                print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")

            print(f"Hạng thẻ hiện tại: {card.tier}")

        # ==================================
        # 4. ĐỔI ĐIỂM
        # ==================================

        case "4":

            print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
            print(
                f"Tỷ giá hiện tại: "
                f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
            )

            card_id = input("Nhập mã thẻ: ").strip()

            card = find_card(card_id)

            if not card:
                print("Không tìm thấy thẻ!")
                continue

            try:
                points_to_use = int(
                    input("Nhập số điểm muốn sử dụng: ")
                )

            except ValueError:
                print("Số điểm không hợp lệ!")
                continue

            success, discount = card.redeem_points(points_to_use)

            if success:
                print(f"\nĐã trừ {points_to_use} điểm.")
                print(
                    f"Khách hàng được giảm giá "
                    f"{discount:,} VNĐ vào hóa đơn!"
                )
                print(f"Số điểm còn lại: {card.points}")
                print(f"Hạng thẻ hiện tại: {card.tier}")

            else:
                print("\nKhông thể đổi điểm!")

                if points_to_use > card.points:
                    print(
                        "Số điểm muốn sử dụng vượt quá "
                        "số điểm hiện có."
                    )

                print(f"Điểm hiện tại của khách: {card.points}")
                print("Điểm cũ được giữ nguyên.")
                print(f"Số điểm sau giao dịch: {card.points}")

        # ==================================
        # 5. CẬP NHẬT TỶ GIÁ
        # ==================================

        case "5":

            print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")

            print(
                f"Tỷ giá hiện tại: "
                f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
            )

            try:
                new_value = int(
                    input("Nhập tỷ giá mới cho 1 điểm: ")
                )

                if new_value <= 0:
                    raise ValueError

            except ValueError:
                print("Tỷ giá không hợp lệ!")
                continue

            MemberCard.update_point_value(new_value)

            print("\nCập nhật tỷ giá thành công!")
            print(
                f"Tỷ giá mới: "
                f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
            )

        # ==================================
        # 6. THOÁT
        # ==================================

        case "6":
            print(
                "\nCảm ơn bạn đã sử dụng "
                "hệ thống thẻ thành viên Rikkei Coffee!"
            )
            break

        # ==================================
        # INVALID
        # ==================================

        case _:
            print("Vui lòng chọn từ 1 đến 6.")