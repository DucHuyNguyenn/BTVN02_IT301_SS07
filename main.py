"""Giao dien dong lenh sao ke tai khoan MB Bank."""

import re
from time import perf_counter

from sao_ke import (
    capacity_steps,
    latest_first,
    make_big_txs,
    make_txs,
    statement_slow,
)


INTEGER_PATTERN = re.compile(r"[+-]?[0-9]+\Z")


def format_amount(amount):
    """Dinh dang so tien co dau, dung dau cham tach hang nghin."""
    return f"{amount:+,}".replace(",", ".") + "đ"


def show_latest(txs):
    """Hien thi k giao dich moi nhat, moi nhat truoc."""
    count_text = input("Số giao dịch: ").strip()
    if not INTEGER_PATTERN.fullmatch(count_text):
        print("Lỗi: Số giao dịch phải là số nguyên không âm")
        return

    try:
        count = int(count_text)
    except ValueError:
        print("Lỗi: Số giao dịch phải là số nguyên không âm")
        return
    if count < 0:
        print("Lỗi: Số giao dịch phải là số nguyên không âm")
        return

    first_index = len(txs) - 1
    last_index = max(-1, len(txs) - count - 1)
    for index in range(first_index, last_index, -1):
        transaction = txs[index]
        print(
            f"{transaction[0]} | {transaction[1]} | "
            f"{format_amount(transaction[2])}"
        )


def next_transaction_code(txs):
    """Sinh ma MB tiep theo sau ma so lon nhat trong lich su."""
    highest_number = 0
    for transaction in txs:
        match = re.fullmatch(r"MB([0-9]+)", transaction[0])
        if match:
            highest_number = max(highest_number, int(match.group(1)))
    return f"MB{highest_number + 1:03d}"


def record_transaction(txs):
    """Kiem tra va ghi mot giao dich moi."""
    content = input("Nội dung: ")
    amount_text = input("Số tiền (âm là tiền ra): ").strip()

    if not content.strip():
        print("Lỗi: Nội dung không được để trống")
        return

    if not INTEGER_PATTERN.fullmatch(amount_text):
        print("Lỗi: Số tiền phải là số nguyên khác 0 (âm là tiền ra)")
        return

    try:
        amount = int(amount_text)
    except ValueError:
        print("Lỗi: Số tiền phải là số nguyên khác 0 (âm là tiền ra)")
        return
    if amount == 0:
        print("Lỗi: Số tiền phải là số nguyên khác 0 (âm là tiền ra)")
        return

    transaction_code = next_transaction_code(txs)
    txs.append([transaction_code, content.strip(), amount])
    print(f"Đã ghi {transaction_code}: {format_amount(amount)}.")


def observe_capacity():
    """Nhap kich thuoc va in cac moc dung luong cua list."""
    count_text = input("Số phần tử (1-100): ").strip()
    if not INTEGER_PATTERN.fullmatch(count_text):
        print("Lỗi: n phải là số nguyên từ 1 đến 100")
        return

    try:
        count = int(count_text)
    except ValueError:
        print("Lỗi: n phải là số nguyên từ 1 đến 100")
        return
    if not 1 <= count <= 100:
        print("Lỗi: n phải là số nguyên từ 1 đến 100")
        return

    print("số phần tử | getsizeof (byte)")
    for item_count, size in capacity_steps(count):
        print(f"{item_count} | {size}")


def measure_statement_methods():
    """Do thoi gian hai cach lap sao ke voi cac kich thuoc du lieu yeu cau."""
    print("n | insert(0) (ms) | đọc từ cuối (ms)")
    for count in (20000, 40000, 80000):
        txs = make_big_txs(count)

        start_time = perf_counter()
        statement_slow(txs)
        slow_milliseconds = (perf_counter() - start_time) * 1000

        start_time = perf_counter()
        latest_first(txs)
        fast_milliseconds = (perf_counter() - start_time) * 1000

        print(f"{count} | {slow_milliseconds:.1f} | {fast_milliseconds:.2f}")


def main():
    """Chay menu sao ke cho den khi nguoi dung chon thoat."""
    txs = make_txs()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")

    while True:
        print("1. Xem sao kê gần nhất")
        print("2. Ghi giao dịch")
        print("3. Quan sát dung lượng list")
        print("4. Đo bản cũ và bản mới")
        print("5. Thoát")
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_latest(txs)
        elif choice == "2":
            record_transaction(txs)
        elif choice == "3":
            observe_capacity()
        elif choice == "4":
            measure_statement_methods()
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5")


if __name__ == "__main__":
    main()
