"""Định dạng số tiền hiển thị trên biên lai chuyển tiền ví MoMo."""


def format_money(amount):
    """Chuỗi số tiền nguyên amount có dấu chấm ngăn cách hàng nghìn, ví dụ 1234567 thành "1.234.567"; số âm có dấu "-" ở đầu."""
    if amount < 0:
        return "-" + format_money(-amount)

    # Trường hợp cơ sở: số có tối đa ba chữ số không cần dấu phân cách.
    if amount < 1000:
        return str(amount)

    # Ghép phần đầu đã định dạng với nhóm ba chữ số cuối.
    leading_part = format_money(amount // 1000)
    last_group = str(amount % 1000)
    if len(last_group) == 1:
        last_group = "00" + last_group
    elif len(last_group) == 2:
        last_group = "0" + last_group
    return leading_part + "." + last_group


def receipt_line(name, amount):
    """Dòng biên lai: tên người nhận đã bỏ khoảng trắng thừa và số tiền kèm "đ"; tên trống ghi "Không rõ người nhận"."""
    normalized_name = " ".join(name.split())
    if not normalized_name:
        normalized_name = "Không rõ người nhận"
    return f"Chuyển tiền cho {normalized_name}: {format_money(amount)}đ"


if __name__ == "__main__":
    for amount in (0, 950, 1000, 1005, 45000, 1234567, 1000005, 2500000000):
        print(format_money(amount))
    print(format_money(-1500000))
    print(receipt_line("  Nguyễn   Văn An ", 1005000))
    print(receipt_line("   ", 20000))
