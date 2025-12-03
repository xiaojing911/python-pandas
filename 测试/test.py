import pandas as pd
import random
from faker import Faker
# 创建Faker实例
fake = Faker()
# 定义数据的数量
num_records = 100
# 生成数据
data = {
 '市区': [fake.city() for _ in range(num_records)],
 '小区': [fake.word().capitalize() + '小区' for _ in range(num_records)],
 '户型': [f"{random.randint(1, 4)} 室 {random.randint(0, 2)} 厅" for _ in range(num_records)],
 '朝向': random.choices(['东', '西', '南', '北', '东南', '东北', '西南','西北'], k=num_records),
 '楼层': [random.randint(1, 30) for _ in range(num_records)],
 '装修情况': random.choices(['精装修', '简单装修', '毛坯'], k=num_records),
 '电梯': random.choices(['有', '无'], k=num_records),
 '面积 (㎡)': [round(random.uniform(20, 200), 2) for _ in range(num_records)],
 '价格(万元)': [round(random.uniform(50, 300), 2) for _ in range(num_records)],
 '年份': [random.choice([2018, 2019, 2020, 2021, 2022]) for _ in range(num_records)]
}
# 创建 DataFrame
df = pd.DataFrame(data)
# 保存为 CSV 文件
df.to_csv('house_sales.csv', index=False, encoding='utf-8-sig')
print("虚拟数据已生成并保存为 house_sales.csv")