import pandas as pdd

wool_df = pdd.read_csv("../数据/tree_survey.csv")

'''
      区域     地块名称   树种 生长情况  树岭段  养护情况 是否古树名木  胸径(cm)    估值(元)    调查年份
0    南山区    深圳湾公园   香樟   健康  成熟期  专业养护      否      45   6800.0  2023.0
1    南山区  大沙河生态长廊  悬铃木   健康  中龄期  专业养护      否      38   5200.0  2023.0
2    南山区     中山公园   银杏   一般  成熟期  一般养护      是      65  25000.0  2023.0
3    南山区     荔香公园   香樟   健康  幼龄期  粗放管理      否      15   1500.0  2024.0
4    南山区     四海公园   垂柳   中等  中龄期  一般养护      否      22   2100.0  2023.0
..   ...      ...  ...  ...  ...   ...    ...     ...      ...     ...
855  盐田区      沙头角   栾树   健康  中龄期  专业养护      否      29   4600.0  2023.0
856  盐田区      沙头角   枫香   健康  成熟期  专业养护      是      56  18900.0  2023.0
857  盐田区      沙头角  椰子树   一般  中龄期  一般养护      否      21   3800.0  2024.0
858  盐田区      沙头角  毛白杨   健康  幼龄期  粗放管理      否      12    900.0     NaN
859  盐田区      沙头角   香樟   健康  成熟期  专业养护      否      43   6700.0  2023.0
'''

quyu = wool_df["区域"].value_counts()
quyu_mean = quyu.mean()

def biaozhu(data):
    quyu_data = quyu[data["区域"]]
    if quyu_data > quyu_mean * 1.2:
        return "高丰富度"
    elif quyu_data > quyu_mean * 0.8:
        return "中丰富度"
    else:
        return "低丰富度"

wool_df["区域丰富度"] = wool_df.apply(biaozhu, axis=1)
wool_df.to_csv('area_richness_mark.csv', index=False)