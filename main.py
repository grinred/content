import tkinter as tk
from datetime import datetime
import read_excel
import ui_path

excel_path = ui_path.open_file()
current_slot = read_excel.get_jam_or_pause_period(excel_path)
last_checked_date = datetime.now().date()


def update_time():
    global current_slot, last_checked_date


    now_dt = datetime.now()
    current_date = now_dt.date()

    if current_date != last_checked_date:
        current_slot = read_excel.get_jam_or_pause_period(excel_path)
        last_checked_date = current_date

    is_jam = current_slot[2]
    time_info = f"{current_slot[0].strftime('%H:%M')} — {current_slot[1].strftime('%H:%M')}"

    label_clock.config(text=now_dt.strftime("%H:%M:%S"))
    label_date.config(text=now_dt.strftime("%d.%m.%Y"))

    if is_jam:
        label_jam_status.config(
            text=f"ПОДАВЛЕННЯ\n{time_info}",
            foreground='#00FF41'
        )
    else:
        label_jam_status.config(
            text=f"ПАУЗА\n{time_info}",
            foreground='#FF3131'
        )

    label_clock.after(1000, update_time)


root = tk.Tk()
root.title("Система Моніторінга")
root.geometry("500x380")
root.configure(background='#121212')

main_frame = tk.Frame(root, bg='#1E1E1E', bd=0, highlightthickness=1, highlightbackground='#333333')
main_frame.place(relx=0.5, rely=0.5, anchor='center', width=450, height=340)

label_jam_status = tk.Label(
    main_frame,
    font=('Segoe UI', 24, 'bold'),
    background='#1E1E1E',
    justify='center'
)
label_jam_status.pack(pady=(20, 5))

line = tk.Frame(main_frame, height=2, width=200, bg='#333333')
line.pack(pady=10)

label_date = tk.Label(
    main_frame,
    font=('Consolas', 28, 'bold'),
    background='#1E1E1E',
    foreground='#888888'
)
label_date.pack(pady=(5, 5))

label_clock = tk.Label(
    main_frame,
    font=('Consolas', 44, 'bold'),
    background='#1E1E1E',
    foreground='#FFFFFF'
)
label_clock.pack(pady=(5, 20))

if __name__ == '__main__':
    update_time()
    root.mainloop()
