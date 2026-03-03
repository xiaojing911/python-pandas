import pandas as pd

# 读取CSV文件（处理可能的BOM头）
df = pd.read_csv('../数据/tree_survey.csv', encoding='utf-8-sig')

# 统计每个区域的记录数
region_counts = df['区域'].value_counts()

# 计算全市平均每个区域的记录数
avg_count = region_counts.mean()

# 定义丰富度判断函数
def classify_richness(count):
    if count > avg_count * 1.2:
        return '高丰富度'
    elif count >= avg_count * 0.8:
        return '中丰富度'
    else:
        return '低丰富度'

# 生成区域到丰富度的映射字典
richness_map = region_counts.apply(classify_richness).to_dict()

# 将丰富度列添加到原数据中
df['区域丰富度'] = df['区域'].map(richness_map)

 # 保存结果（不包含索引）
df.to_csv('area_richness_mark.py.csv', index=False, encoding='utf-8-sig')

# import pandas as pd
#
# # 读取数据
# df = pd.read_csv('../数据/tree_survey.csv')
#
# # 计算每个区域的平均估值（忽略NaN）
# region_avg = df.groupby('区域')['估值(元)'].mean()
# print(region_avg["南山区"])
# # 定义价值区间判断函数
# def get_value_range(row):
#     avg = region_avg[row['区域']]
#     ratio = row['估值(元)'] / avg
#     if ratio < 0.7:
#         return '低价值'
#     elif ratio <= 1.3:
#         return '中价值'
#     else:
#         return '高价值'
#
# # 应用函数
# df['价值区间'] = df.apply(get_value_range, axis=1)
#
# # 添加编号列（从1开始）
# df.insert(0, '编号', range(1, len(df) + 1))
#
# # 选择输出列
# output_cols = ['编号', '地块名称', '胸径(cm)', '估值(元)', '价值区间']
# result_df = df[output_cols]
#
# # 保存结果
# result_df.to_csv('value_range_mark.csv', index=False, encoding='utf-8-sig')