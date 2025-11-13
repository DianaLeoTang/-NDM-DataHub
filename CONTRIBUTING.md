# 贡献指南 | Contributing Guide

感谢您对 **-NDM-DataHub** 的关注！我们欢迎各种形式的贡献。

[English](#english-version) | [中文](#中文版本)

---

## 中文版本

### 🎯 贡献方式

您可以通过以下方式为项目做出贡献：

1. **🐛 报告Bug**: 发现问题请[提交Issue](https://github.com/DianaLeoTang/-NDM-DataHub/issues)
2. **💡 功能建议**: 有新想法？欢迎提交Feature Request
3. **📝 改进文档**: 发现文档错误或可以改进的地方
4. **🔧 代码贡献**: 修复Bug或添加新功能
5. **🌐 翻译工作**: 帮助翻译文档到其他语言
6. **📊 数据贡献**: 分享处理好的数据集或分析案例

### 📋 行为准则

- ✅ **尊重**: 尊重所有贡献者和用户
- ✅ **包容**: 欢迎不同背景和经验的人
- ✅ **专业**: 保持专业和建设性的讨论
- ✅ **协作**: 积极协助他人解决问题
- ❌ **禁止**: 歧视、骚扰、攻击性言论

### 🔧 开发环境设置

#### 1. Fork并克隆仓库

```bash
# Fork项目到您的GitHub账户
# 然后克隆到本地
git clone https://github.com/YOUR_USERNAME/-NDM-DataHub.git
cd -NDM-DataHub

# 添加上游仓库
git remote add upstream https://github.com/DianaLeoTang/-NDM-DataHub.git
```

#### 2. 创建虚拟环境

```bash
# 使用Python 3.8+
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

#### 3. 安装依赖

```bash
# 安装开发依赖
pip install -r requirements.txt
pip install -r requirements-dev.txt  # 开发工具

# 安装pre-commit hooks
pre-commit install
```

#### 4. 运行测试

```bash
# 运行所有测试
pytest

# 运行特定测试
pytest tests/test_pubchem.py

# 生成覆盖率报告
pytest --cov=src --cov-report=html
```

### 🌿 分支管理

我们使用 **Git Flow** 工作流：

- `main`: 稳定的生产版本
- `develop`: 开发分支
- `feature/*`: 新功能分支
- `bugfix/*`: Bug修复分支
- `hotfix/*`: 紧急修复分支

### 📝 提交代码流程

#### 1. 创建功能分支

```bash
# 从develop分支创建
git checkout develop
git pull upstream develop
git checkout -b feature/your-feature-name
```

#### 2. 编写代码

遵循以下规范：

**Python代码风格**:
- 遵循 [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- 使用 `black` 格式化代码
- 使用 `flake8` 检查代码质量
- 使用 `mypy` 进行类型检查

```bash
# 格式化代码
black src/

# 检查代码
flake8 src/
mypy src/
```

**代码规范**:
```python
def get_pubchem_compound(compound_name: str, save: bool = True) -> Optional[Dict]:
    """
    从PubChem获取化合物信息
    
    Parameters
    ----------
    compound_name : str
        化合物名称
    save : bool, default=True
        是否保存到本地文件
        
    Returns
    -------
    Optional[Dict]
        化合物信息字典，如果失败返回None
        
    Examples
    --------
    >>> data = get_pubchem_compound("resveratrol")
    >>> print(data['cid'])
    445154
    """
    # 实现代码
    pass
```

#### 3. 编写测试

所有新功能都需要测试：

```python
# tests/test_pubchem.py
import pytest
from src.ndm_data_toolkit import NDMDataToolkit

def test_get_pubchem_compound():
    """测试PubChem化合物查询"""
    toolkit = NDMDataToolkit()
    result = toolkit.get_pubchem_compound("caffeine")
    
    assert result is not None
    assert 'cid' in result
    assert result['molecular_formula'] == 'C8H10N4O2'

def test_batch_get_pubchem():
    """测试批量查询"""
    toolkit = NDMDataToolkit()
    compounds = ["caffeine", "theobromine"]
    df = toolkit.batch_get_pubchem(compounds)
    
    assert len(df) == 2
    assert 'cid' in df.columns
```

#### 4. 提交更改

遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

```bash
# 提交格式
<type>(<scope>): <subject>

# 类型说明
feat:     新功能
fix:      Bug修复
docs:     文档更新
style:    代码格式（不影响功能）
refactor: 重构
test:     测试相关
chore:    构建/工具相关
perf:     性能优化
```

**示例**:
```bash
git add .
git commit -m "feat(pubchem): add batch query with retry mechanism"
git commit -m "fix(usda): handle API rate limiting error"
git commit -m "docs: update installation guide for Windows users"
```

#### 5. 推送并创建PR

```bash
# 推送到您的Fork
git push origin feature/your-feature-name

# 然后在GitHub上创建Pull Request
# 目标分支: develop
```

### 📋 Pull Request规范

**标题格式**:
```
[类型] 简短描述

例如:
[Feature] Add support for PhytoHub database
[Fix] Resolve DrugBank parsing error
[Docs] Improve API usage examples
```

**PR描述模板**:
```markdown
## 变更说明
简要描述此PR的目的和内容

## 变更类型
- [ ] Bug修复
- [ ] 新功能
- [ ] 文档更新
- [ ] 性能优化
- [ ] 重构
- [ ] 其他

## 相关Issue
Closes #123

## 测试
- [ ] 已添加单元测试
- [ ] 所有测试通过
- [ ] 已手动测试

## 检查清单
- [ ] 代码遵循项目规范
- [ ] 已更新相关文档
- [ ] 已添加/更新测试
- [ ] 所有CI检查通过
- [ ] 已自我审查代码

## 截图（如适用）
[添加截图]

## 其他说明
[补充信息]
```

### 🧪 测试要求

- ✅ 单元测试覆盖率 > 80%
- ✅ 所有现有测试必须通过
- ✅ 新功能必须有对应测试
- ✅ Bug修复必须添加回归测试

### 📚 文档要求

贡献代码时请同步更新文档：

1. **代码文档**:
   - 所有公开函数/类都要有docstring
   - 遵循 NumPy/Google 文档风格
   - 包含参数、返回值、示例

2. **用户文档**:
   - 新功能需要更新README
   - 添加使用示例
   - 更新API文档

3. **更新日志**:
   - 在 CHANGELOG.md 中记录变更

### 🎨 代码审查流程

1. **自动检查**: CI/CD自动运行测试和代码检查
2. **人工审查**: 至少1名维护者审查代码
3. **反馈修改**: 根据审查意见修改代码
4. **合并**: 审查通过后合并到develop分支

### 🔍 审查标准

**代码质量**:
- [ ] 代码清晰易读
- [ ] 遵循项目规范
- [ ] 没有明显的性能问题
- [ ] 错误处理完善

**测试**:
- [ ] 测试覆盖主要逻辑
- [ ] 测试用例充分
- [ ] 边界条件已考虑

**文档**:
- [ ] 代码注释清晰
- [ ] API文档完整
- [ ] 示例代码可运行

### 💡 贡献建议

#### 新手友好的任务

如果您是第一次贡献，可以从这些简单任务开始：

- 📝 修正文档中的拼写错误
- 🌐 翻译文档到其他语言
- 🐛 修复标记为 `good first issue` 的问题
- 📊 添加数据可视化示例
- 🧪 增加测试覆盖率

#### 高级贡献

对于有经验的贡献者：

- 🔧 实现新的数据库支持
- 🚀 性能优化
- 🧠 机器学习模型集成
- 🌐 Web界面开发
- 📱 移动应用开发

### 🎁 认可贡献者

所有贡献者将被列入：
- README.md 的致谢部分
- CONTRIBUTORS.md 文件
- 重大贡献者可成为项目维护者

### 📞 联系方式

有问题或建议？

- 📧 Email: nelson.clark@example.com
- 💬 Discussions: [GitHub Discussions](https://github.com/DianaLeoTang/-NDM-DataHub/discussions)
- 🐛 Issues: [GitHub Issues](https://github.com/DianaLeoTang/-NDM-DataHub/issues)

---

## English Version

### 🎯 Ways to Contribute

You can contribute in several ways:

1. **🐛 Report Bugs**: [Submit an Issue](https://github.com/DianaLeoTang/-NDM-DataHub/issues)
2. **💡 Suggest Features**: Submit a Feature Request
3. **📝 Improve Documentation**: Fix errors or enhance docs
4. **🔧 Code Contributions**: Fix bugs or add features
5. **🌐 Translations**: Help translate docs
6. **📊 Share Data**: Contribute datasets or analysis examples

### 📋 Code of Conduct

- ✅ **Respect**: Respect all contributors and users
- ✅ **Inclusive**: Welcome people of all backgrounds
- ✅ **Professional**: Keep discussions constructive
- ✅ **Collaborative**: Help others solve problems
- ❌ **Prohibited**: Discrimination, harassment, offensive language

### 🔧 Development Setup

#### 1. Fork and Clone

```bash
# Fork the project to your GitHub account
# Then clone locally
git clone https://github.com/YOUR_USERNAME/FoodOmicsToolkit.git
cd FoodOmicsToolkit

# Add upstream remote
git remote add upstream https://github.com/DianaLeoTang/-NDM-DataHub
```

#### 2. Create Virtual Environment

```bash
# Use Python 3.8+
python -m venv venv

# Activate
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

#### 3. Install Dependencies

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
pre-commit install
```

### 🌿 Branch Management

We use **Git Flow**:

- `main`: Stable production
- `develop`: Development branch
- `feature/*`: New features
- `bugfix/*`: Bug fixes
- `hotfix/*`: Urgent fixes

### 📝 Contribution Workflow

Follow the same steps as Chinese version above, with commit messages in English:

```bash
git commit -m "feat(pubchem): add batch query functionality"
git commit -m "fix(usda): resolve API timeout issue"
```

### 📋 Pull Request Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation
- [ ] Performance
- [ ] Refactoring

## Related Issue
Closes #123

## Testing
- [ ] Unit tests added
- [ ] All tests pass
- [ ] Manual testing done

## Checklist
- [ ] Code follows project style
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] CI checks pass
- [ ] Self-reviewed code
```

### 🎁 Recognition

All contributors will be:
- Listed in README.md acknowledgments
- Added to CONTRIBUTORS.md
- Major contributors can become maintainers

### 📞 Contact

- 📧 Email: nelson.clark@example.com
- 💬 [GitHub Discussions](https://github.com/DianaLeoTang/-NDM-DataHub/discussions)
- 🐛 [GitHub Issues](https://github.com/DianaLeoTang/-NDM-DataHub/issues)

---

## 感谢您的贡献！ | Thank You for Contributing!

<div align="center">

**⭐ 您的贡献让这个项目变得更好！**

**⭐ Your contribution makes this project better!**

</div>
