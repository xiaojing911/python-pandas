import pandas as pdd
df = pdd.read_csv("../数据/tree_survey.csv")

quyu_mean = df.groupby("区域")["估值(元)"].mean()
quanshi_wood = df.value_counts("区域")
quanshi_wood_mean = quanshi_wood.mean()

def value_range_mark(vrm):
    guzhi = vrm["估值(元)"]
    guzhi_mean = quyu_mean[vrm["区域"]]
    if guzhi < guzhi_mean * 0.7:
        return "低价值"
    elif guzhi <= guzhi_mean * 1.3:
        return "中价值"
    else:
        return "高价值"

def value_level_mark(vrm):
    guzhi = vrm["估值(元)"]
    if guzhi <= 1000:
        return "一级"
    elif guzhi < 5000:
        return "二级"
    elif guzhi < 10000:
        return "三级"
    else:
        return "四级"

def area_richness_mark(vrm):
    quyu_wood = quanshi_wood[vrm["区域"]]
    if quyu_wood > quanshi_wood_mean * 1.2:
        return "高丰富度"
    elif quyu_wood > quanshi_wood_mean * 0.8:
        return "中丰富度"
    else:
        return "低丰富度"

def area_value_type(vrm):
    quyu_df_mean = quyu_mean[vrm["区域"]]
    if quyu_df_mean > 10000:
        return "高价值"
    elif quyu_df_mean >= 5000:
        return "中价值"
    else:
        return "低价值"


df["编号"] = range(1, len(df) + 1)
df["价值区间"] = df.apply(value_range_mark, axis=1)
df["价值等级"] = df.apply(value_level_mark, axis=1)
df["区域丰富度"] = df.apply(area_richness_mark, axis=1)
df["区域价值类型"] = df.apply(area_value_type, axis=1)
# print(df.head(10))

df_value_range_mark = df[["编号", "地块名称", "胸径(cm)", "估值(元)", "价值区间"]]
df_value_level_mark = df[["编号", "地块名称", "胸径(cm)", "估值(元)", "价值等级"]]
df_area_richness_mark = df[["编号", "地块名称", "区域", "胸径(cm)", "估值(元)", "区域丰富度"]]
df_area_value_type = df[["编号", "地块名称", "区域", "胸径(cm)", "估值(元)", "区域价值类型"]]

print(df_value_range_mark.head(10))
print("")
print(df_value_level_mark.head(10))
print("")
print(df_area_richness_mark.head(10))
print("")
print(df_area_value_type.head(10))

df_value_range_mark.to_csv("../标注后的数据/value_range_mark.csv", index=False)
df_value_level_mark.to_csv("../标注后的数据/value_level_mark.csv", index=False)
df_area_richness_mark.to_csv("../标注后的数据/area_richness_mark.csv", index=False)
df_area_value_type.to_csv("../标注后的数据/area_value_type.csv", index=False)