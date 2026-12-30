import pandas as pdd
df = pdd.read_csv("../数据/en_operations_data.csv")

def huawei(hw):
    hw2 = hw["电池SOH"]
    if hw2 >= 0.8:
        return "在网服役"
    elif 0.65 <= hw2 < 0.8:
        return "降频监测"
    else:
        return "专业拆解"

def xiaomi(mi):
    rei = mi["百公里电耗"]
    rei2 = mi["日均快充次数"]
    if rei <= 15 and rei2 <= 2:
        return "五星低碳"
    elif rei <= 18:
        return "四星良好"
    else:
        return "能耗带调优"

df["battery_lifecycle"] = df.apply(huawei, axis=1)
df["eco_rating"] = df.apply(xiaomi, axis=1)
print(df)