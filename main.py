"""Chương trình menu dòng lệnh màn hình bếp Jollibee. Chạy: python main.py"""
from man_hinh_bep import (
    SCREEN_SIZE,
    add_order,
    bench_window,
    finish,
    make_board,
)

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== JOLLIBEE - MÀN HÌNH BẾP =====")
    print("1. Xem màn hình")
    print("2. Thêm đơn")
    print("3. Bếp làm xong đơn")
    print("4. Đo ba cách giữ N đơn gần nhất")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    board = make_board()

    while True:
        show_menu()
        choice = input("Lựa chọn: ").strip()

        if choice == "1":
            for order in board.orders:
                print(f"{order[0]} | {order[1]}")
            print(f"Đang hiện {len(board.orders)}/{SCREEN_SIZE} đơn")
        elif choice == "2":
            try:
                order, evicted = add_order(board, input("Tên món: "))
                print(f"Đã thêm {order[0]}: {order[1]}.")
                if evicted is not None:
                    print(f"{evicted[0]} rời màn hình.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                order = finish(board, input("Mã đơn: "))
                print(f"Đã xong {order[0]}: {order[1]}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            rows = bench_window(SIZES)
            print("N | del (ms) | cắt lát (ms) | deque (ms)")
            for n, del_ms, slice_ms, deque_ms in rows:
                print(f"{n} | {del_ms:.3f} | {slice_ms:.3f} | {deque_ms:.3f}")
        elif choice == "5":
            print("Bếp đóng ca. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
