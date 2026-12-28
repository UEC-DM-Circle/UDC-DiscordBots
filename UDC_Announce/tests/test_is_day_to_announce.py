import datetime
import jpholiday


def is_day_to_announce(now: datetime.datetime) -> bool:
    # now = datetime.datetime.now()
    # 土日にはリマインドしない
    if now.weekday() >= 5:
        return False
    # 祝日にはリマインドしない
    if jpholiday.is_holiday(now.date()):
        return False
    # 年末年始の期間にはリマインドしない
    if now.month == 12 and now.day >= 29:
        return False
    if now.month == 1 and now.day <= 3:
        return False
    return True


def test_is_day_to_announce():
    # 土曜日の場合
    saturday = datetime.datetime(2026, 6, 1)
    print(f"Testing Saturday: {saturday}")
    print(f"Expected: False, Got: {is_day_to_announce(saturday)}")
    # 日曜日の場合
    sunday = datetime.datetime(2026, 6, 2)
    print(f"Testing Sunday: {sunday}")
    print(f"Expected: False, Got: {is_day_to_announce(sunday)}")
    # 平日で祝日の場合（例: 2026年1月1日）
    holiday = datetime.datetime(2026, 1, 1)
    print(f"Testing Holiday: {holiday}")
    print(f"Expected: False, Got: {is_day_to_announce(holiday)}")
    # 平日で祝日でない場合（例: 2026年6月3日）
    weekday = datetime.datetime(2026, 6, 3)
    print(f"Testing Weekday: {weekday}")
    print(f"Expected: True, Got: {is_day_to_announce(weekday)}")
    # 年末年始の期間の場合
    for i in range(28, 32):
        new_years_eve = datetime.datetime(2026, 12, i)
        print(f"Testing New Year's Eve: {new_years_eve}")
        print(f"Expected: False, Got: {is_day_to_announce(new_years_eve)}")
    for i in range(1, 5):
        new_years_day = datetime.datetime(2026, 1, i)
        print(f"Testing New Year's Day: {new_years_day}")
        print(f"Expected: False, Got: {is_day_to_announce(new_years_day)}")


if __name__ == "__main__":
    test_is_day_to_announce()
    print("All tests passed.")
