"""
营养暗物质(NDM)数据下载和处理工具包
Nutrition Dark Matter Data Toolkit

基于 NEJM 2025 文章数据资源
作者: NelsonClark
日期: 2025-01-15
"""

import os
import requests
import pandas as pd
import json
from pathlib import Path
from typing import Optional, Dict, List
import time
from datetime import datetime

class NDMDataToolkit:
    """NDM数据下载和处理的统一工具类"""
    
    def __init__(self, data_dir: str = "./nutrition_data"):
        """
        初始化工具包
        
        Parameters:
        -----------
        data_dir : str
            数据存储根目录
        """
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        # 创建子目录
        self.subdirs = {
            'foodb': self.data_dir / 'foodb',
            'drugbank': self.data_dir / 'drugbank',
            'usda': self.data_dir / 'usda',
            'pubchem': self.data_dir / 'pubchem',
            'phytohub': self.data_dir / 'phytohub',
            'temp': self.data_dir / 'temp'
        }
        
        for subdir in self.subdirs.values():
            subdir.mkdir(parents=True, exist_ok=True)
    
    # ========== PubChem 数据获取 ==========
    
    def get_pubchem_compound(self, compound_name: str, 
                            save: bool = True) -> Optional[Dict]:
        """
        从PubChem获取化合物信息
        
        Parameters:
        -----------
        compound_name : str
            化合物名称
        save : bool
            是否保存到本地
            
        Returns:
        --------
        dict : 化合物信息字典
        """
        try:
            # 搜索化合物
            search_url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{compound_name}/JSON"
            response = requests.get(search_url, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            
            if 'PC_Compounds' in data:
                compound = data['PC_Compounds'][0]
                
                # 提取关键信息
                compound_info = {
                    'name': compound_name,
                    'cid': compound.get('id', {}).get('id', {}).get('cid'),
                    'molecular_formula': None,
                    'molecular_weight': None,
                    'canonical_smiles': None,
                    'inchi': None,
                    'inchikey': None,
                    'query_date': datetime.now().isoformat()
                }
                
                # 解析属性
                if 'props' in compound:
                    for prop in compound['props']:
                        urn = prop.get('urn', {})
                        label = urn.get('label', '')
                        value = prop.get('value', {})
                        
                        if label == 'Molecular Formula':
                            compound_info['molecular_formula'] = value.get('sval')
                        elif label == 'Molecular Weight':
                            compound_info['molecular_weight'] = value.get('fval')
                        elif label == 'SMILES' and urn.get('name') == 'Canonical':
                            compound_info['canonical_smiles'] = value.get('sval')
                        elif label == 'InChI':
                            compound_info['inchi'] = value.get('sval')
                        elif label == 'InChIKey':
                            compound_info['inchikey'] = value.get('sval')
                
                if save:
                    output_file = self.subdirs['pubchem'] / f"{compound_name.replace(' ', '_')}.json"
                    with open(output_file, 'w', encoding='utf-8') as f:
                        json.dump(compound_info, f, indent=2, ensure_ascii=False)
                    print(f"已保存到: {output_file}")
                
                return compound_info
            
            return None
            
        except Exception as e:
            print(f"获取PubChem数据失败: {compound_name}")
            print(f"错误: {str(e)}")
            return None
    
    def batch_get_pubchem(self, compound_list: List[str], 
                         delay: float = 0.5) -> pd.DataFrame:
        """
        批量获取PubChem数据
        
        Parameters:
        -----------
        compound_list : list
            化合物名称列表
        delay : float
            请求间隔(秒)
            
        Returns:
        --------
        DataFrame : 化合物信息表
        """
        results = []
        
        for i, compound in enumerate(compound_list):
            print(f"正在处理 {i+1}/{len(compound_list)}: {compound}")
            info = self.get_pubchem_compound(compound, save=True)
            
            if info:
                results.append(info)
            
            # 避免请求过快
            if i < len(compound_list) - 1:
                time.sleep(delay)
        
        df = pd.DataFrame(results)
        output_file = self.subdirs['pubchem'] / f"batch_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        df.to_csv(output_file, index=False, encoding='utf-8-sig')
        print(f"\n批量结果已保存到: {output_file}")
        
        return df
    
    # ========== USDA FoodData Central ==========
    
    def get_usda_food(self, food_name: str, api_key: str, 
                     save: bool = True) -> Optional[Dict]:
        """
        从USDA FoodData Central搜索食物
        
        Parameters:
        -----------
        food_name : str
            食物名称
        api_key : str
            USDA API密钥
        save : bool
            是否保存结果
            
        Returns:
        --------
        dict : 食物营养信息
        """
        try:
            base_url = "https://api.nal.usda.gov/fdc/v1/foods/search"
            params = {
                "api_key": api_key,
                "query": food_name,
                "pageSize": 5
            }
            
            response = requests.get(base_url, params=params, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            
            if save and 'foods' in data:
                output_file = self.subdirs['usda'] / f"{food_name.replace(' ', '_')}.json"
                with open(output_file, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                print(f"USDA数据已保存到: {output_file}")
            
            return data
            
        except Exception as e:
            print(f"获取USDA数据失败: {food_name}")
            print(f"错误: {str(e)}")
            return None
    
    def parse_usda_nutrients(self, usda_data: Dict) -> pd.DataFrame:
        """
        解析USDA营养数据为DataFrame
        
        Parameters:
        -----------
        usda_data : dict
            USDA API返回的数据
            
        Returns:
        --------
        DataFrame : 营养成分表
        """
        records = []
        
        if 'foods' in usda_data:
            for food in usda_data['foods']:
                food_description = food.get('description', '')
                fdc_id = food.get('fdcId', '')
                
                if 'foodNutrients' in food:
                    for nutrient in food['foodNutrients']:
                        record = {
                            'fdc_id': fdc_id,
                            'food_description': food_description,
                            'nutrient_name': nutrient.get('nutrientName', ''),
                            'nutrient_number': nutrient.get('nutrientNumber', ''),
                            'value': nutrient.get('value', 0),
                            'unit': nutrient.get('unitName', '')
                        }
                        records.append(record)
        
        return pd.DataFrame(records)
    
    # ========== DrugBank 数据处理 ==========
    
    def check_if_drug(self, compound_name: str, 
                     drugbank_file: Optional[str] = None) -> bool:
        """
        检查化合物是否在DrugBank中(需要预先下载的数据)
        
        Parameters:
        -----------
        compound_name : str
            化合物名称
        drugbank_file : str
            DrugBank CSV文件路径
            
        Returns:
        --------
        bool : 是否为药物
        """
        if not drugbank_file or not os.path.exists(drugbank_file):
            print("DrugBank文件未找到")
            return False
        
        try:
            # 读取DrugBank数据(这里假设是CSV格式)
            drugbank_df = pd.read_csv(drugbank_file, low_memory=False)
            
            # 搜索化合物名称
            result = drugbank_df[
                drugbank_df['Name'].str.lower() == compound_name.lower()
            ]
            
            return len(result) > 0
            
        except Exception as e:
            print(f"检查DrugBank失败: {str(e)}")
            return False
    
    # ========== 数据整合 ==========
    
    def integrate_compound_data(self, 
                               compound_name: str,
                               usda_api_key: Optional[str] = None,
                               drugbank_file: Optional[str] = None) -> Dict:
        """
        整合多个数据源的化合物信息
        
        Parameters:
        -----------
        compound_name : str
            化合物名称
        usda_api_key : str
            USDA API密钥(可选)
        drugbank_file : str
            DrugBank文件路径(可选)
            
        Returns:
        --------
        dict : 整合的化合物信息
        """
        print(f"\n{'='*50}")
        print(f"正在整合化合物数据: {compound_name}")
        print(f"{'='*50}")
        
        result = {
            'compound_name': compound_name,
            'data_sources': [],
            'query_date': datetime.now().isoformat()
        }
        
        # 1. PubChem数据
        print("\n1. 获取PubChem数据...")
        pubchem_data = self.get_pubchem_compound(compound_name, save=True)
        if pubchem_data:
            result.update({
                'pubchem_cid': pubchem_data.get('cid'),
                'molecular_formula': pubchem_data.get('molecular_formula'),
                'molecular_weight': pubchem_data.get('molecular_weight'),
                'smiles': pubchem_data.get('canonical_smiles'),
                'inchikey': pubchem_data.get('inchikey')
            })
            result['data_sources'].append('PubChem')
            print("✓ PubChem数据获取成功")
        else:
            print("✗ PubChem数据获取失败")
        
        # 2. USDA数据
        if usda_api_key:
            print("\n2. 获取USDA数据...")
            usda_data = self.get_usda_food(compound_name, usda_api_key, save=True)
            if usda_data and 'foods' in usda_data:
                result['usda_foods_found'] = len(usda_data['foods'])
                result['data_sources'].append('USDA')
                print(f"✓ USDA数据获取成功 (找到 {len(usda_data['foods'])} 个食物)")
            else:
                result['usda_foods_found'] = 0
                print("✗ USDA数据获取失败")
        
        # 3. DrugBank检查
        if drugbank_file:
            print("\n3. 检查DrugBank...")
            is_drug = self.check_if_drug(compound_name, drugbank_file)
            result['is_drug'] = is_drug
            if is_drug:
                result['data_sources'].append('DrugBank')
                print("✓ 该化合物在DrugBank中找到")
            else:
                print("✗ 该化合物未在DrugBank中找到")
        
        # 保存整合结果
        output_file = self.data_dir / f"integrated_{compound_name.replace(' ', '_')}.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        
        print(f"\n整合数据已保存到: {output_file}")
        print(f"数据来源: {', '.join(result['data_sources'])}")
        
        return result
    
    # ========== 批量处理工作流 ==========
    
    def batch_integrate(self, 
                       compound_list: List[str],
                       usda_api_key: Optional[str] = None,
                       drugbank_file: Optional[str] = None,
                       delay: float = 1.0) -> pd.DataFrame:
        """
        批量整合多个化合物的数据
        
        Parameters:
        -----------
        compound_list : list
            化合物名称列表
        usda_api_key : str
            USDA API密钥
        drugbank_file : str
            DrugBank文件路径
        delay : float
            每个化合物处理间隔(秒)
            
        Returns:
        --------
        DataFrame : 整合结果表
        """
        results = []
        
        total = len(compound_list)
        print(f"\n开始批量处理 {total} 个化合物...\n")
        
        for i, compound in enumerate(compound_list):
            print(f"\n[{i+1}/{total}] 处理: {compound}")
            
            result = self.integrate_compound_data(
                compound,
                usda_api_key=usda_api_key,
                drugbank_file=drugbank_file
            )
            
            results.append(result)
            
            # 避免请求过快
            if i < total - 1:
                print(f"\n等待 {delay} 秒...")
                time.sleep(delay)
        
        # 转换为DataFrame
        df = pd.DataFrame(results)
        
        # 保存结果
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        csv_file = self.data_dir / f"batch_integrated_{timestamp}.csv"
        json_file = self.data_dir / f"batch_integrated_{timestamp}.json"
        
        df.to_csv(csv_file, index=False, encoding='utf-8-sig')
        df.to_json(json_file, orient='records', indent=2, force_ascii=False)
        
        print(f"\n{'='*50}")
        print(f"批量处理完成!")
        print(f"CSV文件: {csv_file}")
        print(f"JSON文件: {json_file}")
        print(f"{'='*50}\n")
        
        return df
    
    # ========== 实用工具函数 ==========
    
    def summarize_data(self) -> Dict:
        """
        统计已下载的数据
        
        Returns:
        --------
        dict : 数据统计信息
        """
        summary = {
            'data_directory': str(self.data_dir),
            'total_size_mb': 0,
            'file_counts': {}
        }
        
        # 统计各子目录的文件数量
        for name, path in self.subdirs.items():
            if path.exists():
                files = list(path.glob('*'))
                summary['file_counts'][name] = len(files)
                
                # 计算总大小
                total_size = sum(f.stat().st_size for f in files if f.is_file())
                summary[f'{name}_size_mb'] = round(total_size / (1024 * 1024), 2)
                summary['total_size_mb'] += summary[f'{name}_size_mb']
        
        summary['total_size_mb'] = round(summary['total_size_mb'], 2)
        
        return summary
    
    def print_summary(self):
        """打印数据统计摘要"""
        summary = self.summarize_data()
        
        print("\n" + "="*50)
        print("NDM数据工具包 - 数据统计")
        print("="*50)
        print(f"数据目录: {summary['data_directory']}")
        print(f"总大小: {summary['total_size_mb']} MB")
        print("\n各数据源文件数:")
        print("-"*50)
        
        for source, count in summary['file_counts'].items():
            size = summary.get(f'{source}_size_mb', 0)
            print(f"  {source:15s}: {count:4d} 文件, {size:8.2f} MB")
        
        print("="*50 + "\n")


# ========== 使用示例 ==========

def example_usage():
    """使用示例"""
    
    # 1. 初始化工具包
    toolkit = NDMDataToolkit(data_dir="./my_nutrition_data")
    
    # 2. 单个化合物查询
    print("示例1: 查询单个化合物")
    allicin_data = toolkit.get_pubchem_compound("allicin", save=True)
    print(json.dumps(allicin_data, indent=2, ensure_ascii=False))
    
    # 3. 批量查询PubChem
    print("\n示例2: 批量查询")
    compounds = [
        "allicin",
        "resveratrol",
        "curcumin",
        "quercetin",
        "epigallocatechin gallate"
    ]
    
    df_pubchem = toolkit.batch_get_pubchem(compounds, delay=0.5)
    print(f"\n获取了 {len(df_pubchem)} 个化合物的数据")
    print(df_pubchem.head())
    
    # 4. USDA数据查询 (需要API密钥)
    # usda_key = "YOUR_API_KEY_HERE"
    # garlic_data = toolkit.get_usda_food("garlic", usda_key, save=True)
    
    # 5. 整合多源数据
    print("\n示例3: 整合多源数据")
    integrated = toolkit.integrate_compound_data(
        "resveratrol",
        # usda_api_key=usda_key,  # 可选
        # drugbank_file="path/to/drugbank.csv"  # 可选
    )
    
    # 6. 批量整合
    # results_df = toolkit.batch_integrate(
    #     compounds,
    #     usda_api_key=usda_key,
    #     drugbank_file="drugbank.csv",
    #     delay=1.0
    # )
    
    # 7. 查看数据统计
    print("\n示例4: 数据统计")
    toolkit.print_summary()


if __name__ == "__main__":
    # 运行示例
    example_usage()
    
    print("""
    
    ========================================
    NDM数据工具包使用完成!
    
    主要功能:
    1. PubChem化合物数据获取
    2. USDA食物营养数据查询
    3. DrugBank药物检查
    4. 多源数据整合
    5. 批量处理工作流
    
    更多信息请参考:
    - 数据下载指南: NDM_数据资源下载指南.md
    - NEJM原文: DOI 10.1056/NEJMra2413243
    ========================================
    """)
