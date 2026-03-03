import pandas as pdd
# 数据
wool_df = pdd.read_csv("../数据/tree_survey.csv")

# 区域平均估值
gps_data = wool_df.groupby("区域")["估值(元)"].mean()

def vale(hw):
    gps = gps_data[hw["区域"]]
    wool = hw["估值(元)"]
    if wool < gps * 0.7:
        return "低价值"
    elif wool < gps * 1.3:
        return "中价值"
    else:
        return "高价值"

wool_df["价值区间"] = wool_df.apply(vale, axis=1)
print(gps_data)
# wool_df.to_csv("../标注后的数据value_range_mark.csv", index=False)
