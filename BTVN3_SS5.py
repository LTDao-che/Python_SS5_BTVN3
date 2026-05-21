
total_rooms = int(input("Nhập số lượng phòng học cần kiểm tra: "))

if total_rooms <= 0:
    print("Số lượng phòng học không hợp lệ")
    print("Chương trình kết thúc")
else:
    for room_index in range(1, total_rooms + 1):
        print(f"\n--- Nhập dữ liệu phòng {room_index} ---")

        num_rows = int(input("Nhập số hàng ghế của phòng: "))
        

        num_cols = int(input("Nhập số ghế trên mỗi hàng: "))
        

        if num_rows > 10 or num_cols > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break  
            
        if num_rows <= 0 or num_cols <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue  
            
        print(f"\nSơ đồ phòng học {room_index}:")
        
        for row_index in range(num_rows):
            for col_index in range(num_cols):
                print("*", end="")  
            print()  
