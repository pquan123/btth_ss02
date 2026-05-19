from datetime import datetime
name = input("Tên bệnh nhân: ")
year_of_birth = int(input("Năm sinh bệnh nhân: "))
day = int(input("Số ngày bị bệnh: "))
Body_temperature = float(input("Nhiệt độ cơ thể: "))
examination_costs = float(input("Chi phí khám: "))

if name == "":
    print("Không được để trống tên")

else:
    if year_of_birth < 1900 or year_of_birth > datetime.now().year:
        print("Năm sinh phải nằm trong khoảng 1900 đến năm hiện tại")

    else:
        if day < 0:
            print("Số ngày bị bệnh phải >= 0")

        else:
            if Body_temperature < 30 or Body_temperature > 45:
                print("Nhiệt độ phải từ 30 đến 45°C")

            else:
                if examination_costs <= 0:
                    print("Chi phí khám phải > 0")

                else:
                    age = datetime.now().year - year_of_birth
                    surcharge = examination_costs * 0.1
                    total_cost = examination_costs + surcharge
                    if Body_temperature > 38 and day > 3:
                        health_status = "Nguy hiểm"

                    elif Body_temperature > 38:
                        health_status = "Sốt cao"

                    elif Body_temperature > 37.5:
                        health_status = "Sốt nhẹ"

                    else:
                        health_status = "Bình thường"

                    # Đánh giá ưu tiên (Nested if)
                    if health_status == "Nguy hiểm":
                        if age > 60:
                            priority = "Cấp cứu"
                        else:
                            priority = "Ưu tiên cao"
                    else:
                        priority = "Bình thường"
                    cost_level = "Cao" if total_cost > 500000 else "Thấp"
                    print("\n--- KẾT QUẢ ---")
                    print("Tên:", name)
                    print("Tuổi:", age)
                    print("Nhiệt độ:", Body_temperature, "°C")
                    print("Số ngày bệnh:", day)
                    print("\nTình trạng:", health_status)
                    print("Mức độ ưu tiên:", priority)
                    print("\nTổng chi phí:", total_cost, "VND")
                    print("Mức chi phí:", cost_level)
