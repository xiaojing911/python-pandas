import pandas as pd
import numpy as np
import random

# 设置随机种子以保证结果可重现
np.random.seed(42)
random.seed(42)

# 定义市区列表
districts = ['朝阳', '海淀', '西城', '东城', '丰台', '石景山', '通州', '昌平', '大兴', '顺义']

# 生成模拟数据
data = []
id_counter = 1

# 为每个市区生成不同数量的房源
for district in districts:
    # 每个市区的房源数量在20-50之间
    num_properties = random.randint(20, 50)
    
    # 为每个市区设置不同的价格区间
    if district in ['朝阳', '海淀', '西城']:
        base_price = 800  # 高价市区
    elif district in ['东城', '丰台']:
        base_price = 600  # 中高价市区
    else:
        base_price = 400  # 其他市区
    
    for _ in range(num_properties):
        # 生成小区名
        estate = f"{district}小区{random.randint(1, 100)}"
        
        # 生成面积（50-200平方米）
        area = random.randint(50, 200)
        
        # 生成价格（基于基础价格±30%浮动）
        price_variation = random.uniform(0.7, 1.3)
        price = round(base_price * price_variation, 1)
        
        data.append({
            '编号': id_counter,
            '小区': estate,
            '市区': district,
            '面积(m²)': area,
            '价格（万元）': price
        })
        
        id_counter += 1

# 创建DataFrame
df = pd.DataFrame(data)

# 保存原始数据
df.to_csv('house_data.csv', index=False, encoding='utf-8-sig')

# 显示数据基本信息
print(f"数据集大小: {df.shape}")
print(f"前5行数据:")
print(df.head())
print("\n各市区房源数量:")
print(df['市区'].value_counts())
print(f"\n价格统计:")
print(f"平均价格: {df['价格（万元）'].mean():.2f}万元")
print(f"最低价格: {df['价格（万元）'].min():.2f}万元")
print(f"最高价格: {df['价格（万元）'].max():.2f}万元")