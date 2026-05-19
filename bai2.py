# print(" --- BLOOD DONOR SCREENING SYSTEM
# donor_age = int(input("Enter donor's age: "))
# donor_weight = float(input("Enter donor's weight (kg): "))

# # Hệ thống kiểm tra diều kiện hiến máu
# if donor_age 18 or donor_weight > 50:
# print("Result: ELIGIBLE. Please proceed to the blood donation room.")
# else:
# print("Result: NOT ELIGIBLE. Thank you for your interest.")

# -")

# code trên lỗi do việc đặt toán tử so sánh logic là or 
#toán tử or này sẽ lấy true khi một trong 2 cái đủ điều kiện đáp ứng 
# vậy nên giải pháp ở đây là dùng and phải đủ điều kiện về tuổi và cân năngj mới được 

# sửa code
print(" --- BLOOD DONOR SCREENING SYSTEM----")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra diều kiện hiến máu
if donor_age > 18 and donor_weight > 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")