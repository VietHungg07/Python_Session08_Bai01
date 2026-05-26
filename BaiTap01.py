while True:
    print("-------HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPE-------")
    print("| 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê     |")
    print("| 2. Chuẩn hóa tên shop                                |")
    print("| 3. Kiểm tra mã giảm giá hợp lệ                       |")
    print("| 4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm |")
    print("| 5. Thoát chương trình                                |")
    print("--------------------------------------------------------")

    choice = input("> Mời bạn chọn chức năng (1-5): ")

    if choice != "1" and choice != "2" and choice != "3" and choice != "4" and choice != "5":
        print("Lựa chọn không hợp lệ ! Vui lòng chọn lại.")
        continue

    if choice == "1":
        user_name = input("Nhập tên tài khoản: ").strip()

        if user_name == "":
            print("Tên tài khoản không được rỗng !")
            continue

        vid_title = input("Nhập tiêu đề video: ")

        vid_describe = input("Nhập mô tả video: ").strip()

        if vid_describe == "":
            print("Mô tả video không được rỗng !")
            continue

        hashtag_in = input("Nhập danh sách hashtag: ")

        hashtag = hashtag_in.split(",")

        clean_hashtag = []

        for tag in hashtag:
            clean_hashtag += [tag.strip()]

        hashtag = clean_hashtag

        user_name = user_name.strip()
        vid_title = vid_title.strip().title()
        vid_describe = vid_describe.strip()

        describe_length = len(vid_describe)
        word_count = len(vid_describe.split())
        hashtag_count = len(hashtag)

        print("========== BÁO CÁO ==========")
        print(f"Tên tài khoản: {user_name}")
        print(f"Tiêu đề video: {vid_title}")
        print(f"Mô tả video: {vid_describe}")
        print(f"Độ dài mô tả: {describe_length}")
        print(f"Số lượng từ: {word_count}")
        print(f"Danh sách hashtag: {hashtag}")
        print(f"Số lượng hashtag: {hashtag_count}")

        print("Mô tả chữ thường:")
        print(vid_describe.lower())

        print("Mô tả chữ hoa:")
        print(vid_describe.upper())

    elif choice == "2":
        if user_name == "":
            print("Chưa có dữ liệu tài khoản !")
            continue
        print(f"Tên tài khoản ban đầu: {user_name}")
        user_name = user_name.lower()
        if not user_name.startswith("@"):
            user_name = f"@{user_name}"
        print(f"Tên tài khoản chuẩn hóa: {user_name}")
    elif choice == "3":
        new_hashtag = input("Nhập hashtag cần kiểm tra: ").strip()
        if new_hashtag == "":
            print("Hashtag không được rỗng !")
        elif not new_hashtag.startswith("#"):
            print("Hashtag phải bắt đầu bằng ký tự #")
        elif len(new_hashtag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự")
        elif " " in new_hashtag:
            print("Hashtag không được chứa khoảng trắng")

        else:
            is_valid = True
            for char in new_hashtag[1:]:
                if not (char.isalnum() or char == "_"):
                    is_valid = False
                    break
            if is_valid:
                print("Hashtag hợp lệ")

                hashtag += [new_hashtag]

                print("Danh sách hashtag hiện tại:")
                print(hashtag)
            else:
                print("Hashtag chứa ký tự không hợp lệ")
    elif choice == "4":
        if vid_describe == "":
            print("Chưa có mô tả video !")
            continue
        keyword = input("Nhập từ khóa cần tìm: ")
        new_keyword = input("Nhập từ khóa thay thế: ")
        if keyword in vid_describe:
            count = vid_describe.count(keyword)
            vid_describe = vid_describe.replace(keyword,new_keyword)
            print("Mô tả sau khi thay thế:")
            print(vid_describe)
            print(f"Số lần xuất hiện: {count}")
        else:
            print("Không tìm thấy từ khóa")
    elif choice == "5":
        print("Thoát chương trình")
        break
