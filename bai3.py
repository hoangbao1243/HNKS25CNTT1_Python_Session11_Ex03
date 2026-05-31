product_list = [
    {"product_id": "SP001", "product_name": "Ao polo nam", "price": 299000, "quantity": 20},
    {"product_id": "SP002", "product_name": "Quan kaki nam", "price": 399000, "quantity": 15},
    {"product_id": "SP003", "product_name": "Vay cong so nu", "price": 459000, "quantity": 10}
]

while True:
    print("""===== HE THONG QUAN LY SAN PHAM YODY =====")
                1. Hien thi danh sach san pham")
                2. Them san pham moi")
                3. Cap nhat thong tin san pham")
                4. Xoa san pham theo ma")
                5. Thoat chuong trinh
""")

    choice = input("Chon chuc nang: ")

    match choice:

        case "1":
            if len(product_list) == 0:
                print("Danh sach san pham hien dang trong.")
            else:
                for i, p in enumerate(product_list, 1):
                    print(f"{i}. Ma SP: {p['product_id']} | Ten: {p['product_name']} | Gia: {p['price']} | So luong: {p['quantity']}")

        case "2":
            ma = input("Nhap ma san pham: ").strip().upper()

            trung = False
            for p in product_list:
                if p["product_id"] == ma:
                    trung = True
                    break

            if trung:
                print("Ma san pham bi trung")
                continue

            ten = input("Nhap ten san pham: ")
            gia = input("Nhap gia san pham: ")
            sl = input("Nhap so luong san pham: ")

            if not gia.isdigit() or not sl.isdigit() or int(gia) <= 0 or int(sl) <= 0:
                print("Gia/So luong khong hop le")
                continue

            product_list.append({
                "product_id": ma,
                "product_name": ten,
                "price": int(gia),
                "quantity": int(sl)
            })

            print("Them san pham thanh cong")

        case "3":
            ma = input("Nhap ma san pham can cap nhat: ").strip().upper()

            tim_thay = False

            for p in product_list:
                if p["product_id"] == ma:
                    tim_thay = True

                    ten = input("Ten moi: ")
                    gia = input("Gia moi: ")
                    sl = input("So luong moi: ")

                    if not gia.isdigit() or not sl.isdigit() or int(gia) <= 0 or int(sl) <= 0:
                        print("Gia/So luong khong hop le")
                        break

                    p["product_name"] = ten
                    p["price"] = int(gia)
                    p["quantity"] = int(sl)

                    print("Cap nhat thanh cong")
                    break

            if not tim_thay:
                print("Khong tim thay ma san pham can cap nhat!")

        case "4":
            ma = input("Nhap ma san pham can xoa: ").strip().upper()

            tim_thay = False

            for p in product_list:
                if p["product_id"] == ma:
                    product_list.remove(p)
                    tim_thay = True
                    print("Xoa san pham thanh cong")
                    break

            if not tim_thay:
                print("Khong tim thay ma san pham can xoa!")

        case "5":
            print("Thoat chuong trinh.")
            break

        case _:
            print("Lua chon khong hop le, vui long nhap lai!")