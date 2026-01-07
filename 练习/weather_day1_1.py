import pandas as pdd
df = pdd.read_csv("../数据/weather_day1.csv")

def temp(temp_max, temp_min):
    temp_ca = temp_max - temp_min # 温差
    if temp_max > 30:
        return "炎热"
    elif 18 < temp_max <= 30 and temp_ca <= 5:
        return "温和"
    elif 18 < temp_max <= 30 and temp_ca >= 5:
        return "温暖"
    else:
        return "寒冷"

df["温度区间"] = df.apply(lambda now: temp(now["最高气温"], now["最低气温"]), axis=1)
df[["城市", "天气", "日期", "星期", "温度区间"]].to_csv("weather_module2_marked_task1.csv", index=False)