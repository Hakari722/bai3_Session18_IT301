"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    clean = text.strip()
    if len(clean) == 5 and clean[2] == ":" and clean[:2].isdigit() and clean[3:].isdigit():
        hour = int(clean[:2])
        minute = int(clean[3:])
        if 8 <= hour <= 23 and 0 <= minute <= 59:
            return clean
    raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    normalized = code.strip().upper()
    for show in shows:
        if show[0].upper() == normalized:
            return show
    raise ValueError(f"Không có suất {normalized}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    normalized = code.strip().upper()
    if not normalized or any(show[0].upper() == normalized for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {normalized}")

    clean_film = film.strip()
    if not clean_film:
        raise ValueError("Tên phim không được để trống")

    clean_time = check_time(time_text)
    seats_clean = seats_text.strip()
    if not seats_clean.isdigit() or not 0 <= int(seats_clean) <= 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([normalized, clean_film, clean_time, int(seats_clean)])
    return normalized


def _comes_before(first, second, mode):
    """Trả True nếu suất first đứng trước suất second theo tiêu chí mode."""
    if mode == "gio":
        return (first[2], first[0]) < (second[2], second[0])
    return (-first[3], first[0]) < (-second[3], second[0])


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    rows = [show[:] for show in shows]
    n = len(rows)
    if n == 0:
        return (rows, 0)

    passes = 0
    for i in range(n - 1):
        swapped = False
        for j in range(0, n - 1 - i):
            if _comes_before(rows[j + 1], rows[j], mode):
                rows[j], rows[j + 1] = rows[j + 1], rows[j]
                swapped = True
        passes += 1
        if not swapped:
            break
    return (rows, passes)


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    qty_clean = qty_text.strip()
    if not qty_clean.isdigit() or not 1 <= int(qty_clean) <= 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    qty = int(qty_clean)
    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]
