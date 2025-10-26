import folium
from folium import plugins
import pandas as pd
import numpy as np
from branca.colormap import LinearColormap

# 创建基础地图 - 以中原地区为中心
m = folium.Map(
    location=[34.5, 113.5],  # 河南中部
    zoom_start=6,
    tiles='CartoDB positron'
)

# 定义文化区域数据（基于维基百科和考古资料的近似坐标）
cultural_data = {
    '裴李岗文化核心区': {
        'coords': [[33.5, 112.5], [34.0, 113.0], [34.5, 112.8], [34.2, 112.0]],
        'type': 'peiligang',
        'description': '裴李岗文化（约公元前7000-5000年）<br>新石器时代早期文化<br>主要特征：磨制石器、陶器、定居农业',
        'sequence': '发展序列：裴李岗文化 → 仰韶文化早期'
    },
    '庙底沟文化核心区': {
        'coords': [[34.0, 110.5], [34.8, 111.5], [35.2, 110.8], [34.5, 109.8]],
        'type': 'miaodigou',
        'description': '庙底沟文化（约公元前4000-3000年）<br>仰韶文化中期<br>主要特征：彩陶、农业村落',
        'sequence': '发展序列：仰韶文化早期 → 庙底沟文化'
    },
    '文化交汇区': {
        'coords': [[34.2, 112.0], [34.8, 112.5], [35.0, 111.8], [34.5, 111.2]],
        'type': 'mixed',
        'description': '文化交汇区域<br>同时受到裴李岗和庙底沟文化影响<br>表现出文化融合特征',
        'sequence': '文化影响：裴李岗文化传统 + 庙底沟文化影响'
    },
    '裴李岗文化扩展区': {
        'coords': [[33.0, 113.5], [33.8, 114.0], [34.0, 113.2], [33.3, 112.8]],
        'type': 'peiligang_extended',
        'description': '裴李岗文化扩展区域<br>文化影响的边缘地带',
        'sequence': '发展序列：裴李岗文化 → 地方性文化演变'
    }
}

# 定义颜色方案
color_map = {
    'peiligang': '#FF6B6B',  # 红色 - 裴李岗文化
    'miaodigou': '#4ECDC4',  # 青色 - 庙底沟文化
    'mixed': '#9B59B6',      # 紫色 - 混合区域
    'peiligang_extended': '#FFA5A5'  # 浅红色 - 裴李岗扩展区
}

# 添加文化区域多边形
for region_name, region_data in cultural_data.items():
    # 计算区域中心点
    coords = region_data['coords']
    center_lat = sum(coord[0] for coord in coords) / len(coords)
    center_lng = sum(coord[1] for coord in coords) / len(coords)
    
    # 创建多边形
    folium.Polygon(
        locations=coords,
        popup=folium.Popup(
            f"<b>{region_name}</b><br><br>"
            f"{region_data['description']}<br><br>"
            f"<i>{region_data['sequence']}</i>",
            max_width=300
        ),
        tooltip=f"点击查看{region_name}详细信息",
        color=color_map[region_data['type']],
        fill_color=color_map[region_data['type']],
        fill_opacity=0.6,
        weight=2,
        opacity=0.8
    ).add_to(m)

# 添加图例
legend_html = '''
<div style="position: fixed; 
     bottom: 50px; left: 50px; width: 250px; height: 160px; 
     background-color: white; border:2px solid grey; z-index:9999; 
     font-size:14px; padding: 10px">
     <p><strong>文化区域图例</strong></p>
     <p><i class="fa fa-square" style="color:#FF6B6B"></i> 裴李岗文化核心区</p>
     <p><i class="fa fa-square" style="color:#FFA5A5"></i> 裴李岗文化扩展区</p>
     <p><i class="fa fa-square" style="color:#4ECDC4"></i> 庙底沟文化核心区</p>
     <p><i class="fa fa-square" style="color:#9B59B6"></i> 文化交汇区域</p>
     <p><small>鼠标悬停查看详细信息</small></p>
</div>
'''
m.get_root().html.add_child(folium.Element(legend_html))

# 添加重要的考古遗址标记
important_sites = [
    {'name': '裴李岗遗址', 'coords': [34.4, 113.7], 'type': 'peiligang', 
     'desc': '裴李岗文化命名遗址，发现大量房址、墓葬和陶器'},
    {'name': '庙底沟遗址', 'coords': [34.8, 111.2], 'type': 'miaodigou',
     'desc': '庙底沟文化命名遗址，以彩陶文化著称'},
    {'name': '贾湖遗址', 'coords': [33.6, 113.9], 'type': 'peiligang',
     'desc': '裴李岗文化重要遗址，发现早期文字符号和骨笛'}
]

for site in important_sites:
    folium.Marker(
        location=site['coords'],
        popup=folium.Popup(
            f"<b>{site['name']}</b><br>{site['desc']}",
            max_width=250
        ),
        tooltip=site['name'],
        icon=folium.Icon(
            color='red' if site['type'] == 'peiligang' else 'blue',
            icon='info-sign'
        )
    ).add_to(m)

# 添加时间轴控件（简化版）
timeline_html = '''
<div style="position: fixed; 
     top: 50px; right: 50px; width: 200px; height: 120px; 
     background-color: white; border:2px solid grey; z-index:9999; 
     font-size:14px; padding: 10px">
     <p><strong>文化时间轴</strong></p>
     <p>裴李岗文化: 约7000-5000 BC</p>
     <p>庙底沟文化: 约4000-3000 BC</p>
     <p><small>时间有重叠，存在文化传承</small></p>
</div>
'''
m.get_root().html.add_child(folium.Element(timeline_html))

# 添加标题
title_html = '''
<h3 align="center" style="font-size:20px"><b>裴李岗与庙底沟文化分布交互地图</b></h3>
'''
m.get_root().html.add_child(folium.Element(title_html))

# 保存地图
m.save('cultural_map.html')

# 在Google Colab中显示地图
try:
    from google.colab import output
    output.enable_custom_widget_manager()
    display(m)
except:
    print("在本地环境中运行，地图已保存为 'cultural_map.html'")
    # 在本地尝试显示
    display(m)

print("交互地图创建完成！")
print("功能说明：")
print("1. 鼠标悬停在彩色区域可查看文化信息")
print("2. 点击区域可查看详细描述和发展序列")
print("3. 地图左侧有文化区域图例")
print("4. 地图右侧有时间轴信息")
print("5. 红色标记为重要考古遗址")