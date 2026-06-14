import pandas as pd
from datetime import time, datetime


# повертає по ключу потрібний графік якщо не має вертає None
def get_current_schedule_from_excel(dict_schedule: dict, day_data):
    if day_data in dict_schedule:
        print(f"Графік за {day_data}")
        return dict_schedule[day_data]
    else:
        print("сьогднішній графік не знайденно/відсутній")
        return None


def get_jam_or_pause_period(path):
    t = datetime.now().time().replace(microsecond=0)
    time_slots = get_current_schedule_from_excel(pd.read_excel(path).to_dict(),datetime.now().strftime('%d.%m.%Y'))

    # Вспомогательная функция для превращения "HH:MM" в объект time
    def parse_t(s):
        h, m = map(int, s.split(':'))
        if h >= 24: return time(23, 59, 59)
        return time(h, m, 0)

    slots_count = len(time_slots)

    for i in range(slots_count):
        # Парсим текущий рабочий слот
        start_str, end_str = time_slots[i].split('-')
        t_start_work = parse_t(start_str)
        t_end_work = parse_t(end_str)

        # 1. ПРОВЕРКА НА РАБОТУ
        if t_start_work <= t <= t_end_work:
            return t_start_work, t_end_work, True

        # 2. ПРОВЕРКА НА ПАУЗУ (между текущим концом и следующим началом)
        if i < slots_count - 1:
            next_start_str = time_slots[i + 1].split('-')[0]
            t_next_start = parse_t(next_start_str)

            if t_end_work < t < t_next_start:
                return t_end_work, t_next_start, False

    return None, None, False
