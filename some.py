from openpyxl import load_workbook

wb = load_workbook(filename="25.05-26.05.xlsx")
sn = wb.sheetnames
sheet = wb["С-band"]
time_stamps = [col[4:] for col in sheet.iter_cols(values_only=True) if "Час \\ Поляризація" in col]
sat_name_list = [col[1:3] for col in sheet.iter_cols(values_only=True) if "Антена" in str(col)]
sat_name_list = list((i[0].split('\n')[1], i[1]) for i in sat_name_list)
freq_delta_list = [i[-8:] for e, i in enumerate(sheet.iter_cols(values_only=True)) if e >= 2]
l = [tuple(zip(freq_delta_list[i], freq_delta_list[i + 1])) for i in range(0, len(freq_delta_list), 2)]

for e, i in enumerate(sat_name_list):
    print(sat_name_list[e], l[e])
