date_str = input("Enter date: ")

date_part, time_part = date_str.split("T")

year, month, day = date_part.split("-")

time_full, tz = time_part.split("+") if "+" in time_part else time_part.split("-")

sign = "+" if "+" in time_part else "-"

hour, minute, sec_micro = time_full.split(":")
second = sec_micro.split(".")[0]

tz_hour = tz.split(":")[0]
tz_hour = str(int(tz_hour))

hour = str(int(hour))

print('Output:',f"{day}-{month}-{year} {hour}:{minute}:{second} {sign}{tz_hour}")
