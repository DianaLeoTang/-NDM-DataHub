# -NDM-DataHub

> 营养暗物质数据资源整合工具包 | Nutrition Dark Matter Data Integration Toolkit

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![NEJM 2025](https://img.shields.io/badge/Based%20on-NEJM%202025-red.svg)](https://doi.org/10.1056/NEJMra2413243)

基于 NEJM 2025 发表的《Chemical Complexity of Food and Implications for Therapeutics》构建的开源数据工具包，用于系统化获取、整合和分析食物化学成分数据。

[English](#english) | [中文文档](#中文文档)

---

## 🌟 项目亮点

- 📚 **全面覆盖**: 整合9大核心数据库（FooDB, PubChem, DrugBank, USDA, PhytoHub等）
- 🤖 **自动化工具**: 提供Python工具包实现批量数据获取和处理
- 📊 **可视化分析**: 内置Jupyter Notebook交互式分析示例
- 🔬 **学术导向**: 基于顶级期刊研究，适用于系统药理学和网络医学研究
- 🆓 **开源免费**: MIT许可证，完全开源

## 📖 背景

食物中含有超过**139,443种化学物质**（营养暗物质, Nutrition Dark Matter），远超USDA数据库追踪的150种基本营养素。这些"暗物质"分子：

- 🎯 影响约**50%的人类蛋白质组**
- 💊 其中**22.55%的药物**也存在于食物中
- 🔬 仅**1.33%**被用于药物开发，存在巨大潜力

本项目旨在为研究人员提供系统化的工具，助力食物分子与健康关系的深入研究。

## 🚀 快速开始

### 安装依赖

```bash
# 克隆项目
git clone https://github.com/NelsonClark/FoodOmicsToolkit.git
cd FoodOmicsToolkit

# 安装Python依赖
pip install -r requirements.txt
```

### 基础使用

```python
from ndm_data_toolkit import NDMDataToolkit

# 初始化工具包
toolkit = NDMDataToolkit(data_dir="./nutrition_data")

# 查询单个化合物
compound_data = toolkit.get_pubchem_compound("resveratrol", save=True)

# 批量查询
compounds = ["allicin", "curcumin", "quercetin"]
df = toolkit.batch_get_pubchem(compounds)

# 整合多源数据
result = toolkit.integrate_compound_data(
    "resveratrol",
    usda_api_key="YOUR_API_KEY"
)
```

### 交互式教程

```bash
# 启动Jupyter Notebook
jupyter notebook NDM_Quick_Start.ipynb
```

## 📁 项目结构

```
FoodOmicsToolkit/
├── README.md                           # 项目说明（本文件）
├── README_EN.md                        # 英文说明
├── LICENSE                             # MIT许可证
├── requirements.txt                    # Python依赖
├── .gitignore                         # Git忽略文件
│
├── docs/                              # 文档目录
│   ├── NDM_数据资源下载指南.md         # 完整数据库下载指南（70页）
│   ├── API_Usage_Guide.md             # API使用详细教程
│   ├── Database_Comparison.md         # 数据库对比分析
│   └── Citation_Guide.md              # 学术引用指南
│
├── src/                               # 源代码
│   ├── ndm_data_toolkit.py            # 核心工具包类
│   ├── pubchem_client.py              # PubChem客户端
│   ├── usda_client.py                 # USDA客户端
│   ├── drugbank_parser.py             # DrugBank解析器
│   └── data_integrator.py             # 数据整合器
│
├── notebooks/                         # Jupyter Notebooks
│   ├── NDM_Quick_Start.ipynb          # 快速入门教程
│   ├── Advanced_Analysis.ipynb        # 高级分析示例
│   ├── Network_Medicine.ipynb         # 网络医学应用
│   └── Visualization_Examples.ipynb   # 可视化示例
│
├── data/                              # 数据目录（gitignore）
│   ├── raw/                           # 原始下载数据
│   ├── processed/                     # 处理后数据
│   └── examples/                      # 示例数据集
│
├── tests/                             # 单元测试
│   ├── test_pubchem.py
│   ├── test_usda.py
│   └── test_integrator.py
│
└── examples/                          # 使用示例
    ├── garlic_analysis.py             # 大蒜化学成分分析
    ├── polyphenol_survey.py           # 多酚类化合物调研
    └── drug_food_overlap.py           # 药物-食物重叠分析
```

## 📊 支持的数据库

| 数据库 | 化合物数 | 访问方式 | 数据类型 | 许可证 |
|--------|---------|---------|---------|--------|
| **FooDB** | 28,000+ | CSV/JSON | 食物成分 | 学术免费 |
| **PubChem** | 110M+ | REST API | 化学结构 | 公共领域 |
| **DrugBank** | 14,000+ | 注册下载 | 药物信息 | 学术免费 |
| **USDA FDC** | 150-188 | REST API | 营养素 | 公共领域 |
| **PhytoHub** | 1,200+ | 在线查询 | 植物化学物 | 免费 |
| **Phenol-Explorer** | 500+ | 在线查询 | 多酚类 | 免费 |
| **BRENDA** | 7,000+ | SOAP API | 酶信息 | 学术免费 |
| **MetaboLights** | N/A | FTP/API | 代谢组学 | CC0 |
| **PTFI** | 18,000+ | 注册下载 | 食物代谢组 | 学术免费 |

## 🔧 功能特性

### 数据获取
- ✅ PubChem化合物自动查询
- ✅ USDA食物营养数据获取
- ✅ DrugBank药物信息检索
- ✅ 批量处理和并行下载
- ✅ 自动重试和错误处理

### 数据整合
- ✅ 多源数据自动匹配
- ✅ InChIKey标准化
- ✅ 数据冲突解决
- ✅ 缺失值处理
- ✅ 元数据追踪

### 分析工具
- ✅ 分子性质计算
- ✅ 药物相似性分析
- ✅ 食物-药物重叠检测
- ✅ 网络拓扑分析
- ✅ 可视化生成

## 📈 使用案例

### 案例1: 大蒜化学成分全景分析

```python
# 分析大蒜中的所有化学成分
toolkit = NDMDataToolkit()

# USDA仅追踪69种营养素
usda_data = toolkit.get_usda_food("garlic, raw", api_key)

# 但实际含有6802种小分子
# 包括: 蒜素、ajoene、对香豆酸等关键生物活性物质
garlic_molecules = toolkit.query_foodb("garlic")
```

### 案例2: 多酚类化合物的药物潜力评估

```python
# 分析常见多酚是否也是药物
polyphenols = [
    "resveratrol", "quercetin", "curcumin", 
    "epigallocatechin gallate", "rosmarinic acid"
]

results = toolkit.batch_integrate(
    polyphenols,
    check_drugbank=True
)

# 生成药物-食物重叠网络
network = toolkit.build_drug_food_network(results)
```

### 案例3: 个性化营养建议系统

```python
# 基于用户基因型和疾病状态推荐食物
user_profile = {
    'diseases': ['hypertension', 'diabetes'],
    'genotype': {'APOE': 'ε4/ε3'},
    'avoid_drugs': ['warfarin']
}

recommendations = toolkit.get_personalized_foods(
    user_profile,
    target_pathways=['lipid_metabolism', 'glucose_regulation']
)
```

## 🧪 应用领域

- 🔬 **系统药理学**: 食物分子-蛋白质相互作用网络
- 🏥 **精准营养**: 个性化饮食推荐系统
- 💊 **药物发现**: 从食物分子筛选先导化合物
- 📊 **流行病学**: 饮食-疾病关联分析
- 🧬 **网络医学**: 食物介导的疾病模块调控

## 📚 学术引用

如果本项目对您的研究有帮助，请引用：

### 原始文章
```bibtex
@article{menichetti2025chemical,
  title={Chemical Complexity of Food and Implications for Therapeutics},
  author={Menichetti, Giulia and Barab{\'a}si, Albert-L{\'a}szl{\'o} and Loscalzo, Joseph},
  journal={New England Journal of Medicine},
  volume={392},
  number={18},
  pages={1836--1845},
  year={2025},
  publisher={Massachusetts Medical Society},
  doi={10.1056/NEJMra2413243}
}
```

### 本工具包
```bibtex
@software{foodomicstoolkit2025,
  author={NelsonClark},
  title={FoodOmicsToolkit: Nutrition Dark Matter Data Integration Toolkit},
  year={2025},
  url={https://github.com/NelsonClark/FoodOmicsToolkit},
  version={1.0.0}
}
```

## 🤝 贡献指南

欢迎贡献！请遵循以下步骤：

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

详见 [CONTRIBUTING.md](CONTRIBUTING.md)

## 🐛 问题反馈

发现bug或有功能建议？请[提交Issue](https://github.com/NelsonClark/FoodOmicsToolkit/issues)

## 📜 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 👨‍💻 作者

**NelsonClark**
- 机构: 顺丰科技 Frontend Developer
- 研究方向: 医学AI、网络医学、药物副作用预测
- GitHub: [@NelsonClark](https://github.com/NelsonClark)
- Email: nelson.clark@example.com

## 🙏 致谢

- **Barabási Lab** - 营养暗物质概念的提出者
- **NEJM** - 发表原创研究论文
- **数据库维护者** - FooDB, DrugBank, USDA等团队
- **开源社区** - 各种Python包的开发者

## 🔗 相关链接

- 📄 [NEJM原文](https://doi.org/10.1056/NEJMra2413243)
- 🌐 [Barabási Lab](https://barabasi.com/)
- 📊 [FooDB官网](https://foodb.ca/)
- 🔬 [Network Medicine书籍](http://networkmedicine.org/)
- 🎓 [Periodic Table of Food Initiative](https://foodperiodictable.org/)

## 📊 项目统计

![GitHub stars](https://img.shields.io/github/stars/NelsonClark/FoodOmicsToolkit?style=social)
![GitHub forks](https://img.shields.io/github/forks/NelsonClark/FoodOmicsToolkit?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/NelsonClark/FoodOmicsToolkit?style=social)

![GitHub last commit](https://img.shields.io/github/last-commit/NelsonClark/FoodOmicsToolkit)
![GitHub issues](https://img.shields.io/github/issues/NelsonClark/FoodOmicsToolkit)
![GitHub pull requests](https://img.shields.io/github/issues-pr/NelsonClark/FoodOmicsToolkit)

---

## 📅 更新日志

### v1.0.0 (2025-01-15)
- 🎉 首次发布
- ✨ 支持9大核心数据库
- 📚 完整文档和教程
- 🧪 示例代码和Notebook
- 🧰 核心工具包类实现

---

<div align="center">

**⭐ 如果觉得有用，请给个Star支持一下！⭐**

Made with ❤️ by NelsonClark

[返回顶部](#-NDM-DataHub)

</div>
