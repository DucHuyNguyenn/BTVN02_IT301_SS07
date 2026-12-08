"""Cac ham xu ly sao ke giao dich MB Bank."""

import sys


def make_txs():
    """Tao lich su mau gom 5 giao dich theo thu tu cu den moi."""
    return [
        ["MB001", "Mua tạp hóa", -350000],
        ["MB002", "Nhận lương", 15000000],
        ["MB003", "Chuyển khoản cho mẹ", -2000000],
        ["MB004", "Hoàn tiền Shopee", 120000],
        ["MB005", "Tiền nhà", -4500000],
    ]


def make_big_txs(n):
    """Tao n giao dich gia lap theo thu tu cu den moi."""
    return [
        [f"MB{index + 1:06d}", f"Giao dịch {index + 1}", index + 1]
        for index in range(n)
    ]


def statement_slow(txs):
    """Dung sao ke moi nhat truoc bang cach chen tung giao dich vao dau."""
    statement = []
    for transaction in txs:
        statement.insert(0, transaction)
    return statement


def latest_first(txs):
    """Tra ve sao ke moi nhat truoc bang cach doc lich su tu cuoi."""
    statement = []
    for index in range(len(txs) - 1, -1, -1):
        statement.append(txs[index])
    return statement


def capacity_steps(n):
    """Tra ve cac moc kich thuoc list thay doi khi append n phan tu."""
    items = []
    previous_size = sys.getsizeof(items)
    steps = [(0, previous_size)]

    for item_count in range(1, n + 1):
        items.append(None)
        current_size = sys.getsizeof(items)
        if current_size != previous_size:
            steps.append((item_count, current_size))
            previous_size = current_size

    return steps
