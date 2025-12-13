import pandas as pd
# 读取房屋销售数据
data = pd.read_csv("/home/xiaojing/git/python-pandas/数据/house.csv" )
# 计算每个市区的平均价格
average_prices = data.groupby('市区')['价格(万元)'].mean().reset_index()
average_prices.columns = ['市区', '平均价格']
# 合并原数据和平均价格
data = data.merge(average_prices, on='市区', how='left', suffixes=('', '_avg'))
# 定义价格区间标注
def classify_price(price, avg_price):
    if price < avg_price * 0.7:
        return '经济型'
    elif 0.7 <= price <= avg_price * 1.3:
        return '中档型'
    else:
        return '高端型'

# 添加价格区间列
data['价格区间'] = data.apply(lambda row: classify_price(row['价格(万元)'],row['平均价格']), axis=1)
# 添加编号列
data['编号'] = range(1, len(data) + 1)
# 保存为 CSV 文件
data[['编号', '小区', '面积 (㎡)', '价格(万元)', '价格区间']].to_csv('../price_range_mark.csv', index=False, encoding='utf-8-sig')
print("价格区间标注已完成，保存为 price_range_mark.csv")