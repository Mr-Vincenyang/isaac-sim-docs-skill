# Isaac Sim 文档查询技能 (Isaac Sim Documentation Skill)

<p align="center">
  <img src="https://img.shields.io/badge/Isaac%20Sim-5.1.0-brightgreen" alt="Isaac Sim 5.1.0"/>
  <img src="https://img.shields.io/badge/Python-3.7%2B-blue" alt="Python 3.7+"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="MIT License"/>
  <img src="https://img.shields.io/badge/Platform-OpenCode%2FOmnicode-orange" alt="OpenCode/Omnicode"/>
</p>

<p align="center">
  <b>用于查询 NVIDIA Isaac Sim 5.1.0 文档的 AI 智能体技能</b>
</p>

<p align="center">
  🔍 <b>305 篇文档</b> • ⚡ <b>快速搜索</b> • 🤖 <b>智能体就绪</b> • 📚 <b>完整覆盖</b>
</p>

<p align="center">
  <a href="README.md">English</a> | <b>中文</b>
</p>

---

## 📋 目录

- [项目概览](#项目概览)
- [功能特点](#功能特点)
- [安装方法](#安装方法)
- [快速开始](#快速开始)
- [使用指南](#使用指南)
- [智能体集成](#智能体集成)
- [API 参考](#api-参考)
- [文档覆盖范围](#文档覆盖范围)
- [使用示例](#使用示例)
- [贡献指南](#贡献指南)
- [许可证](#许可证)

---

## 🎯 项目概览

Isaac Sim 文档查询技能是一个全面的 AI 智能体工具，可即时访问 NVIDIA Isaac Sim 5.1.0 文档。它使 AI 智能体能够搜索、浏览和检索 305 篇 Markdown 文档的内容，涵盖安装、教程、API 和最佳实践。

### 为什么选择这个技能？

- **即时答案**：无需再手动搜索文档
- **AI 智能体原生**：专为 AI 助手集成而设计
- **完整覆盖**：索引了全部 305 篇 Isaac Sim 5.1.0 文档
- **快速性能**：预构建索引，搜索耗时 <10ms
- **轻松集成**：支持 OpenCode、Omnicode 和独立 Python 使用

---

## ✨ 功能特点

### 🔍 智能搜索
- **语义搜索**：通过关键词、主题或概念查找文档
- **相关性排序**：按匹配质量排序结果
- **自动建议**：输入错误时提供"您是想搜索？"建议
- **多词支持**：使用多个关键词进行搜索

### 📂 浏览与探索
- **30 个分类**：按主题组织（安装、ROS 2、传感器等）
- **分类筛选**：浏览特定领域的所有文档
- **层级视图**：按主题结构导航

### 📖 内容检索
- **完整文档访问**：获取完整 Markdown 内容
- **智能提取**：自动识别相关章节
- **代码示例**：提取和格式化代码片段

### 🤖 智能体集成
- **OpenCode 就绪**：原生支持 skill.yaml
- **Python API**：可在任何 Python 项目中导入使用
- **示例智能体**：包含完整可运行的实现
- **系统提示词**：可直接使用的智能体指令模板

---

## 🚀 安装方法

### 系统要求

- Python 3.7 或更高版本
- 15MB 磁盘空间（文档 + 索引）

### 方法一：直接下载

```bash
# 克隆仓库
git clone https://github.com/yourusername/isaac-sim-docs-skill.git
cd isaac-sim-docs-skill

# 安装（无需依赖 - 仅使用标准库）
python3 -c "from isaac_sim_docs import query_docs; print('✓ 安装成功')"
```

### 方法二：OpenCode/Omnicode

```bash
# 复制到 OpenCode 技能目录
mkdir -p ~/.config/opencode/skills
cp -r isaac-sim-docs ~/.config/opencode/skills/

# 验证安装
cd ~/.config/opencode/skills/isaac-sim-docs
python3 query_docs.py "installation"
```

### 方法三：pip 安装（即将推出）

```bash
pip install isaac-sim-docs-skill
```

---

## ⚡ 快速开始

### 1. 命令行使用

```bash
# 搜索 ROS 2 导航教程
python3 query_docs.py "ros2 navigation"

# 获取特定文档内容
python3 query_docs.py "ros2_tutorials/tutorial_ros2_navigation.md" --action get_content

# 列出所有分类
python3 query_docs.py "" --action list_categories

# 浏览分类
python3 query_docs.py "ROS 2" --action list_category
```

### 2. Python API

```python
from query_docs import query_docs

# 搜索相机设置
result = query_docs("camera sensor setup", action="search")
for item in result["results"][:3]:
    print(f"{item['title']}: {item['path']}")

# 获取完整内容
doc = query_docs("sensors/isaacsim_sensors_camera.md", action="get_content")
print(doc["content"][:1000])  # 前 1000 个字符
```

### 3. 交互式演示

```bash
# 运行演示模式
python3 agent_example.py --demo

# 交互模式
python3 agent_example.py --interactive
```

---

## 📖 使用指南

### 搜索操作

该技能支持 4 种主要操作：

| 操作 | 描述 | 示例 |
|------|------|------|
| `search` | 查找相关文档 | `query_docs("URDF import")` |
| `get_content` | 检索完整文档 | `query_docs("path/to/file.md", action="get_content")` |
| `list_category` | 按分类浏览 | `query_docs("ROS 2", action="list_category")` |
| `list_categories` | 显示所有分类 | `query_docs("", action="list_categories")` |

### 搜索示例

```python
# 安装帮助
query_docs("install ubuntu workstation requirements")

# ROS 2 教程
query_docs("ros2 navigation slam turtlebot")

# 机器人设置
query_docs("URDF import robot configuration")

# 传感器
query_docs("camera calibration lidar sensor")

# Isaac Lab
query_docs("reinforcement learning isaac lab policy")

# 合成数据
query_docs("replicator synthetic data generation")
```

---

## 🤖 智能体集成

### OpenCode / Omnicode

添加到您的 `opencode.yaml`：

```yaml
skills:
  - path: ~/.config/opencode/skills/isaac-sim-docs
    auto_load: true
```

在对话中使用：
```
用户：如何在 Isaac Sim 中设置相机？

智能体：/skill isaac-sim-docs query="camera setup python" action=search

智能体：根据文档，以下是创建相机的方法...
```

### 系统提示词集成

添加到智能体的系统提示词：

```
您可以访问 isaac-sim-docs 技能来查询 NVIDIA Isaac Sim 
5.1.0 文档（305 个文件，30 个分类）。

当用户询问以下主题时：
- Isaac Sim 的安装和设置
- ROS/ROS2 集成
- 机器人仿真和设置
- 传感器和相机
- 合成数据生成
- Isaac Lab（强化学习）
- Python 脚本编写
- 运动规划

使用 isaac-sim-docs 技能：
- action: "search" - 查找相关文档
- action: "get_content" - 检索完整文档
- action: "list_category" - 按主题浏览
- action: "list_categories" - 查看所有主题

示例：/skill isaac-sim-docs query="URDF import" action=search
```

### 自定义智能体示例

```python
import sys
sys.path.insert(0, './isaac-sim-docs')

from query_docs import query_docs

class IsaacSimAssistant:
    def answer(self, question):
        # 搜索文档
        result = query_docs(question, action="search", max_results=3)
        
        if not result.get("results"):
            return "我找不到关于该主题的文档。"
        
        # 获取最佳匹配
        best = result["results"][0]
        content = query_docs(best["path"], action="get_content")
        
        # 返回格式化答案
        return f"基于 '{best['title']}'：\n\n{content['content'][:1000]}..."

# 使用
assistant = IsaacSimAssistant()
response = assistant.answer("如何创建相机？")
print(response)
```

---

## 📚 API 参考

### `query_docs(query, action="search", max_results=10)`

用于搜索和检索文档的主要查询函数。

**参数：**
- `query` (str)：搜索词或文件路径
- `action` (str)：操作类型（"search"、"get_content"、"list_category"、"list_categories"）
- `max_results` (int)：搜索操作的最大结果数

**返回：** 包含结果的字典

**示例：**

```python
# 搜索
result = query_docs("ros2 navigation", action="search")
# 返回：{"success": True, "results": [...], "count": 10}

# 获取内容
result = query_docs("index.md", action="get_content")
# 返回：{"success": True, "title": "...", "content": "...", "length": 5000}

# 列出分类
result = query_docs("", action="list_categories")
# 返回：{"success": True, "categories": [...]}
```

---

## 📊 文档覆盖范围

### 统计数据

- **总文档数**：305 个 Markdown 文件
- **分类数**：30 个
- **索引术语**：2,093 个
- **大小**：9.5 MB（Markdown），1.7 MB（索引）
- **搜索速度**：<10ms
- **覆盖率**：Isaac Sim 5.1.0 文档的 100%

### 分类列表

| 分类 | 文件数 | 描述 |
|------|--------|------|
| **安装** | 20 | 工作站、容器、云端安装指南 |
| **ROS 2** | 33 | ROS/ROS2 集成教程 |
| **Isaac Lab** | 8 | 强化学习框架 |
| **传感器** | 20 | 相机、激光雷达、IMU、接触传感器 |
| **机器人设置** | 25 | URDF 导入、配置、教程 |
| **机器人仿真** | 15 | 控制器、运动规划 |
| **合成数据** | 22 | 用于合成数据生成的 Replicator |
| **Python 脚本** | 10 | 核心 API、独立脚本 |
| **运动规划** | 15 | RMPflow、cuRobo、轨迹生成 |
| **数字孪生** | 10 | 仓库物流、Cortex |
| **+ 20 更多** | ... | 使用 list_categories 查看完整列表 |

---

## 💡 使用示例

### 示例 1：安装帮助

```python
# 用户询问："如何在 Ubuntu 上安装 Isaac Sim？"
result = query_docs("install ubuntu workstation", action="search")

# 最佳结果："Workstation Installation"
# 获取完整指南
install_guide = query_docs("installation/install_workstation.md", action="get_content")
print(install_guide["content"])
```

### 示例 2：教程发现

```python
# 用户想要 ROS 2 相机教程
result = query_docs("ros2 camera publisher tutorial", action="search")

for doc in result["results"][:5]:
    print(f"📖 {doc['title']}")
    print(f"   路径：{doc['path']}")
```

### 示例 3：代码示例

```python
# 查找 Python 相机设置代码
result = query_docs("camera python create example", action="search")

# 获取 Python 脚本文档
doc = query_docs("python_scripting/environment_setup.md", action="get_content")

# 提取代码块（实现您自己的解析器）
content = doc["content"]
# ... 解析并显示代码示例
```

### 示例 4：故障排除

```python
# 用户遇到 URDF 导入问题
result = query_docs("URDF import troubleshooting error", action="search")

if result["results"]:
    print("找到故障排除指南：")
    for doc in result["results"]:
        print(f"- {doc['title']}")
```

---

## 🏗️ 项目结构

```
isaac-sim-docs-skill/
├── isaac-sim-docs/              # 技能包
│   ├── skill.yaml               # OpenCode 技能定义
│   ├── query_docs.py            # 主要查询接口
│   ├── build_index.py           # 索引构建器
│   ├── isaac-sim-docs-index.json # 预构建搜索索引
│   ├── agent_example.py         # 示例智能体实现
│   ├── README.md                # 技能文档
│   ├── USAGE.md                 # 详细使用指南
│   └── SUMMARY.md               # 包摘要
├── isaac-sim-5.1.0-docs-md/     # 文档（305 个文件）
│   ├── index.md
│   ├── installation/
│   ├── ros2_tutorials/
│   ├── sensors/
│   └── ...
├── README.md                    # 本文件
├── LICENSE                      # MIT 许可证
└── CONTRIBUTING.md              # 贡献指南
```

---

## 🤝 贡献指南

我们欢迎贡献！请参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 了解指南。

### 参与方式

- 🐛 报告 Bug
- 💡 建议新功能
- 📖 改进文档
- 🔧 提交代码
- 🧪 添加测试
- 🔍 审查 PR

### 开发设置

```bash
# 克隆仓库
git clone https://github.com/YOUR_USERNAME/isaac-sim-docs-skill.git
cd isaac-sim-docs-skill

# 创建分支
git checkout -b feature/your-feature-name

# 测试
python3 query_docs.py "test query"

# 提交 PR
```

---

## 📝 许可证

本项目采用 MIT 许可证 - 详情请参阅 [LICENSE](LICENSE) 文件。

**注意**：文档内容由 © NVIDIA Corporation 版权所有。本技能提供对文档的访问，但不声称拥有其所有权。

---

## 🙏 致谢

- **NVIDIA** 创建 Isaac Sim 和全面的文档
- **OpenCode/Omnicode** 社区提供技能框架
- 帮助改进本项目的贡献者

---

## 📞 支持

- **Issues**: [GitHub Issues](https://github.com/yourusername/isaac-sim-docs-skill/issues)
- **讨论**: [GitHub Discussions](https://github.com/yourusername/isaac-sim-docs-skill/discussions)
- **文档**: [Isaac Sim 官方文档](https://docs.isaacsim.omniverse.nvidia.com/5.1.0/)

---

## 🗺️ 路线图

- [ ] 支持 Isaac Sim 4.2.0
- [ ] 基于向量的语义搜索
- [ ] 代码片段提取
- [ ] Web 界面
- [ ] VS Code 扩展
- [ ] 更多智能体框架集成

---

## ⭐ 星标历史

如果您觉得这个项目有帮助，请考虑给它一个星标！

[![Star History Chart](https://api.star-history.com/svg?repos=yourusername/isaac-sim-docs-skill&type=Date)](https://star-history.com/#yourusername/isaac-sim-docs-skill&Date)

---

<p align="center">
  <b>为机器人和 AI 社区制作 ❤️</b>
</p>

<p align="center">
  <a href="https://docs.isaacsim.omniverse.nvidia.com">Isaac Sim 文档</a> •
  <a href="https://github.com/yourusername/isaac-sim-docs-skill">GitHub</a> •
  <a href="https://pypi.org/project/isaac-sim-docs-skill">PyPI</a>
</p>
