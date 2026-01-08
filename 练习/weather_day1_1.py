import pandas as pdd
df = pdd.read_csv("../数据/weather_day1.csv")


def temp(temp_max, temp_min):
    temp_ca = temp_max - temp_min
    if temp_max > 30:
        return "炎热"
    elif 18 <= temp_max <= 30 and temp_ca > 5:
        return "温和"
    elif 18 <= temp_max <= 30 and temp_ca < 5:
        return "温暖"
    else:
        return "寒冷"


def weather(weather_data, temp_max, temp_min):
    if weather_data in ["晴", "多云", "多云转晴", "晴转多云"] and temp_max < 30 and temp_min > 18:
        return "适合"
    elif weather_data in ["阴", "风"] and 10 < temp_min < 20 < temp_max < 30:
        return "注意"
    else:
        return "不建议"


df["温度区间"] = df.apply(lambda now: temp(now["最高气温"], now["最低气温"]), axis=1)
df["出行建议"] = df.apply(lambda now: weather(now["天气"], now["最高气温"], now["最低气温"]), axis=1)

df[["城市", "天气", "日期", "星期", "温度区间"]].to_csv("../标注后的数据/weather_module2_marked_task1.csv", index=False)
df[["城市", "最高气温", "最低气温", "天气", "日期", "星期", "出行建议"]].to_csv("../标注后的数据/weather_module2_marked_task2.csv", index=False)

# print(pdd.read_csv("../标注后的数据/weather_module2_marked_task1.csv").head(10))
mine = pdd.read_csv("../标注后的数据/weather_module2_marked_task2.csv")
print(mine[mine["出行建议"] == "适合"].head(10))