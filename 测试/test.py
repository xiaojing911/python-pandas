import matplotlib.pyplot as plt
import numpy as np

# 设置中文字体（如果需要显示中文）
plt.rcParams['font.sans-serif'] = ["WenQuanYi Micro Hei Mono"]
plt.rcParams['axes.unicode_minus'] = False

# 示例数据 - 请替换为您的实际数据
# 广州一周平均最高气温和最低气温（示例值，单位：℃）
days = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']
avg_high_temp = [28, 29, 30, 31, 30, 29, 28]  # 平均最高气温
avg_low_temp = [22, 23, 24, 25, 24, 23, 22]   # 平均最低气温

# 准备雷达图数据
# 角度设置（将一周7天均匀分布在360度圆周上）
angles = np.linspace(0, 2 * np.pi, len(days), endpoint=False).tolist()

# 使图形闭合
avg_high_temp = avg_high_temp + [avg_high_temp[0]]
avg_low_temp = avg_low_temp + [avg_low_temp[0]]
angles = angles + [angles[0]]
days_with_closure = days + [days[0]]

# 创建图形
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, polar=True)

# 绘制最高气温线
ax.plot(angles, avg_high_temp, 'o-', linewidth=2, color='#FF6B6B', label='平均最高气温')
ax.fill(angles, avg_high_temp, alpha=0.25, color='#FF6B6B')

# 绘制最低气温线
ax.plot(angles, avg_low_temp, 'o-', linewidth=2, color='#4ECDC4', label='平均最低气温')
ax.fill(angles, avg_low_temp, alpha=0.25, color='#4ECDC4')

# 设置标签
ax.set_xticks(angles[:-1])
ax.set_xticklabels(days, fontsize=12)
ax.set_yticklabels([])  # 隐藏径向标签

# 设置标题和图例
plt.title('广州一周气温变化雷达图\n（示例数据）', size=16, pad=20)
plt.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))

# 设置网格线
ax.grid(True, linestyle='--', alpha=0.5)

# 设置径向范围（根据实际数据调整）
max_temp = max(max(avg_high_temp), max(avg_low_temp))
min_temp = min(min(avg_high_temp), min(avg_low_temp))
ax.set_ylim(min_temp - 2, max_temp + 2)

# 添加数值标签
for i, (angle, high, low) in enumerate(zip(angles[:-1], avg_high_temp[:-1], avg_low_temp[:-1])):
    ax.text(angle, high + 0.5, f'{high}°C', ha='center', va='bottom', fontsize=10, color='#FF6B6B')
    ax.text(angle, low - 0.5, f'{low}°C', ha='center', va='top', fontsize=10, color='#4ECDC4')

# 调整布局
plt.tight_layout()

# 保存图表
plt.savefig('guangzhou_temperature_radar.png', dpi=300, bbox_inches='tight')
plt.show()

# 打印数据表（供参考）
print("广州一周气温数据（示例）：")
print("=" * 40)
print(f"{'星期':<10}{'最高气温(℃)':<15}{'最低气温(℃)':<15}")
print("-" * 40)
for i in range(7):
    print(f"{days[i]:<10}{avg_high_temp[i]:<15}{avg_low_temp[i]:<15}")
print("=" * 40)