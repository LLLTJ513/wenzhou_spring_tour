# 🌸 温州大学城春日漫游

基于Streamlit的温州大学城旅游数据可视化应用，采用春天色彩主题设计。

## ✨ 功能特性

| 页面 | 功能 |
|------|------|
| 🌸 首页总览 | 全局指标 + 春季推荐 + 景点地图 |
| 🏛️ 景点介绍 | 6个景点详情 + 春季特色 + 评分 |
| 🗺️ 路线规划 | 一日游时间线 + 时间/费用图表 |
| 🍜 美食推荐 | 8种美食 + 春季时令 + 雷达图 |
| 📊 数据分析 | 交互式图表 + 统计分析 |
| 🌤️ 春日天气 | 实时天气 + 穿衣建议 + 赏花日历 |

## 🛠️ 技术栈

- **Python 3.10+**
- **Streamlit** - 交互式Web应用框架
- **Plotly** - 交互式可视化图表
- **Pandas** - 数据处理
- **requests** - 天气API调用

## 🚀 本地运行

```bash
# 1. 克隆仓库
git clone https://github.com/你的用户名/wenzhou_spring_tour.git
cd wenzhou_spring_tour

# 2. 安装依赖
pip install -r requirements.txt

# 3. 爬取数据
python scrape_data.py

# 4. 运行应用
streamlit run app.py
```

## 📁 项目结构

```
wenzhou_spring_tour/
├── app.py                  # Streamlit主应用
├── scrape_data.py          # 数据爬取脚本
├── requirements.txt        # Python依赖
├── README.md               # 项目说明
├── .streamlit/
│   └── config.toml         # Streamlit主题配置
└── data/                   # 爬取的数据(CSV)
    ├── attractions.csv     # 景点数据
    ├── routes.csv          # 路线数据
    ├── food.csv            # 美食数据
    ├── weather.csv         # 天气数据
    └── transport.csv       # 交通数据
```

## 🌐 在线部署

### GitHub + Streamlit Cloud

1. 创建GitHub仓库并推送代码
2. 访问 https://share.streamlit.io
3. 使用GitHub账号登录
4. 点击 **New app** → 选择仓库 → 选择 `app.py` → **Deploy**

## 📝 课程信息

- **课程名称**：数据可视化
- **学生姓名**：李添键
- **学号**：24211870237

## 📄 License

MIT License
