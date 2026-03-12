import pandas as pdd

df = pdd.read_csv("../数据/tree_survey.csv")
diqu_mean = df.groupby("区域")["估值(元)"].mean()


def bijiao(hw):
    menoy = hw["估值(元)"]
    menoy_mean = diqu_mean[hw["区域"]]
    if menoy < menoy_mean * 0.7:
        return "低价值"
    elif menoy <= menoy_mean * 1.3:
        return "中价值"
    else:
        return "高价值"


df["价值区间"] = df.apply(bijiao, axis=1)
df["编号"] = range(1, len(df) + 1)
df2 = df[["编号", "地块名称", "胸径(cm)", "估值(元)", "价值区间"]]
print(df2)