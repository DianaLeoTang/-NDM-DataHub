# 营养暗物质(NDM)数据资源下载指南

基于 NEJM 2025年5月文章：**Chemical Complexity of Food and Implications for Therapeutics**

---

## 📊 核心数据库资源

### 1. **FooDB - 食物成分数据库**
**最大的食物化学成分数据库**

**数据规模**: 28,000+ 化学物质，1000+ 食物

**官方网站**: https://foodb.ca/

**数据下载页面**: https://foodb.ca/downloads

**可用数据格式**:
- CSV格式 (2020-04-07更新)
- JSON格式 (2020-04-07更新)  
- MySQL数据库格式 (2020-04-07更新)
- 质谱数据 (2022-10-13更新)

**直接下载链接**:
```bash
# CSV/JSON格式
wget https://foodb.ca/public/system/downloads/foodb_2020_04_07_json.zip

# MySQL数据库
wget https://foodb.ca/public/system/downloads/foodb_2020_4_7_mysql.tar.gz

# XML格式
wget https://foodb.ca/public/system/downloads/foodb_2020_4_7_xml.tar.gz
```

**使用条款**: 
- 免费用于非商业用途
- 商业使用需获得作者明确许可
- 必须引用FooDB原始出版物

**R语言访问示例**:
```r
# 使用massdatabase包
library(massdatabase)
compound_data <- download_foodb_compound()
```

---

### 2. **USDA FoodData Central - 美国农业部食物数据库**
**官方营养成分标准数据库**

**数据规模**: 150-188种核心营养成分

**官方网站**: https://fdc.nal.usda.gov/

**数据类型**:
- Foundation Foods (基础食物分析数据)
- SR Legacy (历史标准参考数据)
- FNDDS (调查数据)
- Branded Foods (品牌食品标签数据)
- Experimental Foods (实验性食物数据)

**API访问**:
```python
import requests

# API端点
base_url = "https://api.nal.usda.gov/fdc/v1/"

# 搜索食物
params = {
    "api_key": "YOUR_API_KEY",  # 从 https://fdc.nal.usda.gov/api-key-signup.html 获取
    "query": "garlic"
}

response = requests.get(f"{base_url}foods/search", params=params)
data = response.json()
```

**批量下载**:
```bash
# 完整数据库CSV格式
# 访问 https://fdc.nal.usda.gov/download-datasets.html
wget https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_csv_2024-10-31.zip
```

**数据许可**: 公共领域，无需许可，建议引用来源

---

### 3. **PhytoHub - 植物化学物质代谢物数据库**
**专注于膳食植物化学物质及其代谢物**

**数据规模**: 
- 1200+ 多酚类、萜类、生物碱等
- 350+ 食物来源
- 560+ 人类/动物代谢物

**官方网站**: https://phytohub.eu/

**数据内容**:
1. 化学结构和标识符
2. 理化数据
3. 主要膳食来源
4. 已知人类代谢物
5. 计算机预测代谢物
6. 单同位素质量和光谱数据

**访问方式**:
- 在线浏览查询（免费）
- 按食物来源搜索
- 按化学名称搜索
- 按分子式搜索
- 按单同位素质量搜索

**数据下载**: 
- 目前主要通过网页界面查询
- 可联系开发团队获取批量数据访问权限
- 邮箱: phytohub@inrae.fr

**引用信息**:
```
Rothwell JA, Fillâtre Y, Martin AR, et al. 
PhytoHub V1.4: A new release for the online database dedicated 
to food phytochemicals and their human metabolites. 
Database (Oxford). 2016.
```

---

### 4. **Phenol-Explorer - 多酚含量数据库**
**全球最全面的食物多酚数据库**

**数据规模**: 
- 35,000+ 含量值
- 500种多酚
- 400+ 食物
- 来自1300+科学出版物的60,000+原始数据点

**官方网站**: http://phenol-explorer.eu/

**数据内容**:
1. 多酚含量数据
2. 代谢物数据
3. 药代动力学数据
4. 食品加工保留因子 (155种食物, 139种多酚, 35种加工方法)

**访问方式**:
- 在线查询（免费）
- 简单搜索：直接输入多酚或食物名称
- 高级搜索：多维度比较分析

**数据下载**:
- 可下载Microsoft Access格式文件
- 包含50种多酚（主要是黄酮类苷元）
- 访问网站下载页面

**API信息**: 暂无公开API

**引用信息**:
```
Rothwell JA, Perez-Jimenez J, Neveu V, et al.
Phenol-Explorer 3.0: a major update of the Phenol-Explorer 
database to incorporate data on the effects of food processing 
on polyphenol content. Database (Oxford). 2013;2013:bat070.
```

---

### 5. **DrugBank - 药物及药物靶点数据库**
**综合性药物-蛋白质相互作用数据库**

**数据规模**: 
- 14,000+ 药物条目（包括2700+ FDA批准药物）
- 4,300+ 非冗余蛋白序列
- 200+ 数据字段/每个药物

**官方网站**: https://go.drugbank.com/

**学术免费版下载**:

**注册账号** (必需):
1. 访问 https://go.drugbank.com/
2. 创建免费学术账户
3. 验证电子邮件

**下载方式**:

**方法1: 网页下载**
```
1. 登录账户
2. 访问 https://go.drugbank.com/releases/latest
3. 选择所需数据集:
   - All Full Database (XML/CSV)
   - Approved Structures (SDF)
   - Target/Enzyme/Transporter 数据
```

**方法2: 命令行下载** (需要账户凭证)
```bash
# 下载完整数据库
curl -Lfv -o drugbank_full.zip -u YOUR_EMAIL:YOUR_PASSWORD \
  https://go.drugbank.com/releases/latest/downloads/all-full-database

# 下载特定版本
curl -Lfv -o drugbank_5-1-9.zip -u YOUR_EMAIL:YOUR_PASSWORD \
  https://go.drugbank.com/releases/5-1-9/downloads/all-full-database
```

**方法3: Python下载器**
```bash
pip install drugbank-downloader
```

```python
import os
from drugbank_downloader import download_drugbank

username = os.getenv('DRUGBANK_USERNAME')  
password = os.getenv('DRUGBANK_PASSWORD')

# 下载最新版本
path = download_drugbank(
    version='5.1.9',
    username=username,
    password=password
)

print(f"Downloaded to: {path}")
# 默认位置: ~/.data/drugbank/5.1.9/full database.xml.zip
```

**API访问** (需要商业许可证):
```python
import requests

headers = {
    "Authorization": "Bearer YOUR_API_TOKEN",
    "Content-Type": "application/json"
}

# 搜索药物
response = requests.get(
    "https://api.drugbank.com/v1/drugs/search",
    headers=headers,
    params={"q": "aspirin"}
)
```

**数据许可**:
- 学术用途: 免费 (CC BY-NC 4.0)
- 商业用途: 需购买许可证
- Open Data集: 公共领域 (CC0 1.0)

**引用信息**:
```
Wishart DS, Feunang YD, Guo AC, et al.
DrugBank 5.0: a major update to the DrugBank database for 2018. 
Nucleic Acids Res. 2018;46(D1):D1074-D1082.
```

---

### 6. **PubChem - 化学信息数据库**
**全球最大的开放化学数据库**

**数据规模**: 110+ 百万化合物

**官方网站**: https://pubchem.ncbi.nlm.nih.gov/

**数据下载**:

**FTP批量下载**:
```bash
# Compound数据
wget -r -np -nH --cut-dirs=3 \
  ftp://ftp.ncbi.nlm.nih.gov/pubchem/Compound/CURRENT-Full/SDF/

# JSON格式
wget -r -np -nH --cut-dirs=3 \
  ftp://ftp.ncbi.nlm.nih.gov/pubchem/Compound/CURRENT-Full/JSON/
```

**PUG REST API**:
```python
import requests

# 通过名称搜索
compound_name = "resveratrol"
url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{compound_name}/JSON"
response = requests.get(url)
data = response.json()

# 通过CID获取详细信息
cid = "445154"  # resveratrol的CID
url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/property/MolecularFormula,MolecularWeight,CanonicalSMILES/JSON"
response = requests.get(url)
properties = response.json()
```

**Python SDK**:
```bash
pip install pubchempy
```

```python
import pubchempy as pcp

# 搜索化合物
compounds = pcp.get_compounds('caffeine', 'name')
for compound in compounds:
    print(compound.cid, compound.molecular_formula)

# 通过InChI Key搜索
compound = pcp.get_compounds('RYYVLZVUVIJVGH-UHFFFAOYSA-N', 'inchikey')[0]
print(compound.synonyms)
```

**数据许可**: 公共领域，完全免费

---

### 7. **BRENDA - 酶数据库**
**全球最大的酶功能信息数据库**

**数据规模**: 
- 7000+ 不同酶
- 150,000+ 反应
- 来自130,000+ 文献引用

**官方网站**: https://www.brenda-enzymes.org/

**访问方式**:
1. **网页查询** (免费，需注册)
2. **SOAP API** (编程访问)
3. **批量下载** (需许可证)

**SOAP API示例**:
```python
from suds.client import Client

# 连接到BRENDA SOAP服务
url = 'https://www.brenda-enzymes.org/soap/brenda_zeep.wsdl'
client = Client(url)

# 获取特定EC号的信息
password = "YOUR_PASSWORD"  # 注册后获得
ec_number = "1.1.1.1"  # 酒精脱氢酶

result = client.service.getECNumber(password, ec_number)
print(result)
```

**Python BRENDA Parser**:
```bash
pip install brendapy
```

```python
from brendapy import BrendaParser

# 解析BRENDA文本文件
parser = BrendaParser()
entries = parser.parse("brenda_download.txt")

# 查询特定酶
enzyme = entries["1.1.1.1"]
print(enzyme.substrates)
print(enzyme.km_values)
```

**数据许可**: 
- 学术使用免费（需注册）
- 商业使用需联系获取许可证

---

### 8. **MetaboLights - 代谢组学数据库**
**EMBL-EBI的代谢组学实验数据仓库**

**官方网站**: https://www.ebi.ac.uk/metabolights/

**数据内容**:
- 代谢组学实验数据
- 质谱和NMR数据
- 原始数据和处理后数据
- 实验元数据

**数据下载**:

**FTP访问**:
```bash
# 浏览所有研究
wget -r -np ftp://ftp.ebi.ac.uk/pub/databases/metabolights/studies/public/

# 下载特定研究
study_id="MTBLS1"
wget -r -np ftp://ftp.ebi.ac.uk/pub/databases/metabolights/studies/public/${study_id}/
```

**REST API**:
```python
import requests

# 搜索研究
api_base = "https://www.ebi.ac.uk/metabolights/ws"
response = requests.get(f"{api_base}/studies")
studies = response.json()

# 获取特定研究详情
study_id = "MTBLS1"
response = requests.get(f"{api_base}/studies/{study_id}")
study_details = response.json()

# 下载研究文件列表
response = requests.get(f"{api_base}/studies/{study_id}/files")
files = response.json()
```

**数据许可**: 公共领域，CC0

---

### 9. **Periodic Table of Food Initiative (PTFI)**
**美国心脏协会主导的食物化学全面表征项目**

**项目网站**: https://foodperiodictable.org/

**数据访问**: https://precision.heart.org/ptfi-data-resource

**当前状态** (截至2024年8月):
- 328/1650种食物已完成分析
- 参考数据集: 165种化合物类别
- 发现数据集: 18,000种化合物（462种结构已解析）

**数据下载**:
- 需要注册账户
- 提供CSV格式下载
- 包含非靶向代谢组学数据

**访问方法**:
```
1. 访问 https://precision.heart.org/
2. 创建账户
3. 访问PTFI数据资源
4. 下载可用数据集
```

**数据许可**: 需遵守使用条款，学术使用免费

---

## 🧬 补充数据资源

### 10. **HMDB - 人类代谢组数据库**
**网站**: https://hmdb.ca/
**内容**: 40,000+ 人类代谢物
**下载**: https://hmdb.ca/downloads

### 11. **KEGG - 京都基因与基因组百科全书**
**网站**: https://www.kegg.jp/
**内容**: 代谢通路、酶、化合物
**API**: https://www.kegg.jp/kegg/rest/

### 12. **ChEMBL - 生物活性小分子数据库**
**网站**: https://www.ebi.ac.uk/chembl/
**内容**: 2+ 百万生物活性化合物
**下载**: https://www.ebi.ac.uk/chembl/downloads

### 13. **STITCH - 化学-蛋白质相互作用网络**
**网站**: http://stitch.embl.de/
**内容**: 化合物-蛋白质相互作用
**下载**: http://stitch.embl.de/download/

---

## 🛠️ 计算工具和软件包

### 1. **MoLFormer - 分子语言模型**
**用途**: 分子嵌入和相似性分析
**GitHub**: https://github.com/IBM/molformer
```bash
pip install molformer
```

### 2. **AlphaFold 3**
**用途**: 蛋白质-配体结构预测
**网站**: https://alphafold.ebi.ac.uk/
**服务器**: https://golgi.sandbox.google.com/

### 3. **NetMedPy**
**用途**: 大规模网络医学筛选
**GitHub**: https://github.com/menicgiulia/NetMedPy
```bash
pip install netmedpy
```

### 4. **CPIExtract**
**用途**: 化合物-蛋白质相互作用数据提取
**预印本**: https://www.biorxiv.org/content/10.1101/2024.07.03.601957v1

---

## 📚 数据访问工作流示例

### 完整研究流程Python脚本

```python
import pandas as pd
import requests
import pubchempy as pcp

# 1. 从FooDB获取食物化学物质列表
def get_foodb_compounds():
    """
    下载并解析FooDB数据
    """
    # 假设已下载CSV文件
    compounds_df = pd.read_csv('foodb_compounds.csv')
    return compounds_df

# 2. 从PubChem获取化学结构信息
def enrich_with_pubchem(compound_name):
    """
    使用PubChem丰富化合物信息
    """
    try:
        compounds = pcp.get_compounds(compound_name, 'name')
        if compounds:
            compound = compounds[0]
            return {
                'CID': compound.cid,
                'MolecularFormula': compound.molecular_formula,
                'MolecularWeight': compound.molecular_weight,
                'CanonicalSMILES': compound.canonical_smiles,
                'InChI': compound.inchi,
                'InChIKey': compound.inchikey
            }
    except:
        return None

# 3. 从DrugBank检查是否为药物
def check_drugbank(inchikey, username, password):
    """
    检查化合物是否在DrugBank中
    """
    # 使用DrugBank API (需要许可证)
    # 这里仅为示例
    api_url = f"https://api.drugbank.com/v1/drugs?inchikey={inchikey}"
    headers = {"Authorization": f"Bearer YOUR_TOKEN"}
    
    response = requests.get(api_url, headers=headers)
    if response.status_code == 200:
        return response.json()
    return None

# 4. 从USDA获取营养数据
def get_usda_nutrition(food_name, api_key):
    """
    获取USDA营养数据
    """
    base_url = "https://api.nal.usda.gov/fdc/v1/foods/search"
    params = {
        "api_key": api_key,
        "query": food_name,
        "dataType": "Foundation"
    }
    
    response = requests.get(base_url, params=params)
    if response.status_code == 200:
        return response.json()
    return None

# 5. 整合工作流
def integrate_food_molecule_data(compound_name):
    """
    整合多个数据库的信息
    """
    result = {
        'compound_name': compound_name
    }
    
    # PubChem数据
    pubchem_data = enrich_with_pubchem(compound_name)
    if pubchem_data:
        result.update(pubchem_data)
    
    # DrugBank数据
    if 'InChIKey' in result:
        drugbank_data = check_drugbank(
            result['InChIKey'],
            'your_email',
            'your_password'
        )
        result['is_drug'] = drugbank_data is not None
    
    return result

# 使用示例
if __name__ == "__main__":
    # 分析大蒜中的蒜素
    allicin_data = integrate_food_molecule_data("allicin")
    print(allicin_data)
    
    # 批量处理
    compounds = ['allicin', 'resveratrol', 'curcumin', 'quercetin']
    results = []
    
    for compound in compounds:
        data = integrate_food_molecule_data(compound)
        results.append(data)
    
    # 保存结果
    df = pd.DataFrame(results)
    df.to_csv('enriched_food_molecules.csv', index=False)
    print("数据整合完成！")
```

---

## ⚠️ 重要注意事项

### 许可证和使用限制

1. **学术vs商业使用**
   - 多数数据库对学术使用免费
   - 商业使用通常需要付费许可证
   - 务必查看每个数据库的具体条款

2. **引用要求**
   - 使用任何数据库数据都应引用原始出版物
   - 在论文方法部分说明数据来源和访问日期

3. **API使用限制**
   - 注意速率限制（rate limits）
   - 避免过度请求导致IP被封
   - 建议使用sleep()间隔请求

4. **数据更新**
   - 数据库定期更新
   - 记录下载时的版本号
   - 考虑定期检查更新

### 数据质量考虑

1. **交叉验证**
   - 使用多个数据库交叉验证信息
   - 注意不同数据库间的数据一致性

2. **完整性**
   - 很多化合物缺少完整的注释
   - NDM库中仅6.45%有实验验证的绑定数据

3. **标准化**
   - 使用InChIKey等标准标识符
   - 注意同义词和命名差异

---

## 📖 推荐阅读和引用

### 关键文献

1. **NDM概念论文**:
   ```
   Barabási AL, Menichetti G, Loscalzo J. 
   The unmapped chemical complexity of our diet. 
   Nat Food. 2020;1(1):33-37.
   ```

2. **NDM综述**:
   ```
   Menichetti G, Barabási AL, Loscalzo J. 
   Decoding the foodome: molecular networks connecting diet and health. 
   Annu Rev Nutr. 2024;44:257-288.
   ```

3. **NEJM文章**:
   ```
   Menichetti G, Barabási AL, Loscalzo J. 
   Chemical Complexity of Food and Implications for Therapeutics. 
   N Engl J Med. 2025;392(18):1836-1845.
   ```

4. **网络医学**:
   ```
   Barabási AL, Gulbahce N, Loscalzo J. 
   Network medicine: a network-based approach to human disease. 
   Nat Rev Genet. 2011;12(1):56-68.
   ```

---

## 💡 实用技巧

### 高效数据下载

```bash
# 创建数据目录结构
mkdir -p ~/nutrition_data/{foodb,drugbank,usda,pubchem,phytohub}

# 使用tmux避免长时间下载中断
tmux new -s data_download

# 使用wget镜像整个目录
wget --mirror --no-parent --no-host-directories \
     --cut-dirs=3 ftp://ftp.ncbi.nlm.nih.gov/pubchem/

# 使用aria2c加速下载
aria2c -x 16 -s 16 https://foodb.ca/downloads/foodb_2020_04_07_json.zip
```

### 数据管理

```python
# 使用SQLite管理本地数据
import sqlite3
import pandas as pd

# 创建数据库
conn = sqlite3.connect('nutrition_data.db')

# 导入FooDB数据
foodb_df = pd.read_csv('foodb_compounds.csv')
foodb_df.to_sql('foodb_compounds', conn, if_exists='replace', index=False)

# 导入USDA数据
usda_df = pd.read_csv('usda_nutrients.csv')
usda_df.to_sql('usda_nutrients', conn, if_exists='replace', index=False)

# 关联查询
query = """
SELECT f.compound_name, f.food_source, u.nutrient_value
FROM foodb_compounds f
LEFT JOIN usda_nutrients u ON f.food_source = u.food_description
WHERE f.compound_class = 'Polyphenol'
"""
result = pd.read_sql_query(query, conn)
```

---

## 🔗 其他有用资源

### 教程和文档
- **FooDB教程**: https://foodb.ca/about
- **DrugBank文档**: https://docs.drugbank.com/
- **PubChem帮助**: https://pubchemdocs.ncbi.nlm.nih.gov/

### 社区和支持
- **Bioinformatics Stack Exchange**: https://bioinformatics.stackexchange.com/
- **Reddit r/bioinformatics**: https://www.reddit.com/r/bioinformatics/

### 相关项目
- **FoodMine项目**: https://github.com/barabasilab/foodmine
- **GroceryDB**: 超加工食品数据库
- **LOTUS**: 天然产物数据库

---

## 📧 联系和帮助

如果您在数据下载或使用过程中遇到问题：

1. **FooDB**: 联系 info@foodb.ca
2. **DrugBank**: 访问 https://go.drugbank.com/support
3. **USDA**: 访问 https://fdc.nal.usda.gov/contact-us.html
4. **PhytoHub**: 联系 phytohub@inrae.fr

---

**文档版本**: 1.0  
**最后更新**: 2025-01-15  
**基于**: NEJM 2025;392(18):1836-1845

**免责声明**: 本指南仅供学术研究参考。使用任何数据库前请仔细阅读其使用条款和许可证要求。作者不对因使用本指南导致的任何数据使用违规负责。
