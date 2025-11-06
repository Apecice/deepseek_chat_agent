# DeepSeek AI Agent

这是一个基于 DeepSeek 大模型和 LangChain 框架构建的智能代理，支持使用工具（如网络搜索）来回答问题。

## 功能特性

- 🤖 集成 DeepSeek Chat 模型
- 🔍 支持 Tavily Search 网络搜索（专为 AI 设计的搜索引擎）
- 💬 交互式命令行对话界面
- 🛠️ 基于 LangChain 的工具调用能力

## 环境要求

- Python 3.8 或更高版本
- DeepSeek API Key
- Tavily API Key（免费注册：https://tavily.com/）

## 安装步骤

1. 克隆或下载项目到本地

2. 安装依赖包：
```bash
pip install -r requirements.txt
```

或者使用 Python 3 明确指定：
```bash
python3 -m pip install -r requirements.txt
```

3. 配置环境变量

确保项目根目录下有 `.env` 文件，并配置以下内容：
```
DEEPSEEK_API_KEY=your_deepseek_api_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com
TAVILY_API_KEY=your_tavily_api_key_here
```

**获取 API Key：**
- DeepSeek API Key: 访问 https://platform.deepseek.com/
- Tavily API Key: 访问 https://tavily.com/ 免费注册（每月 1000 次免费搜索）

**注意**：请不要将 `.env` 文件提交到版本控制系统中。

## 运行项目

使用以下命令启动代理：

```bash
python3 deepseek_chat_agent.py
```

启动后，您可以在命令行中与 AI 代理进行对话。代理可以：
- 回答各种问题
- 使用网络搜索获取最新信息
- 进行推理和分析

## 使用示例

```
DeepSeek 工具使用代理已启动！这个代理可以搜索网络信息。
输入 '退出' 结束对话。
--------------------------------------------------
你: 今天的天气怎么样？
DeepSeek: [代理会使用搜索工具查找天气信息并回答]
--------------------------------------------------
你: 退出
对话结束，再见！
```

## 退出程序

输入以下任一命令即可退出：
- `退出`
- `exit`
- `quit`
- 或按 `Ctrl+C`

## 项目结构

```
ai-agent/
├── deepseek_chat_agent.py  # 主程序文件
├── requirements.txt         # 项目依赖
├── .env                     # 环境变量配置（需自行创建）
└── README.md               # 项目说明文档
```

## 依赖说明

主要依赖包：
- `langchain`: LangChain 核心框架
- `langchain-openai`: OpenAI 兼容的 LangChain 集成
- `langchain-community`: LangChain 社区工具集
- `python-dotenv`: 环境变量管理
- `tavily-python`: Tavily Search API（专为 AI 设计的搜索引擎）

## 故障排除

### 问题：ModuleNotFoundError: No module named 'langchain_openai'

**解决方案**：
1. 确保使用正确的 Python 版本（建议使用 `python3` 而不是 `python`）
2. 重新安装依赖：
```bash
python3 -m pip install -r requirements.txt --force-reinstall
```

### 问题：错误：请先在 .env 文件中设置 DEEPSEEK_API_KEY 或 TAVILY_API_KEY

**解决方案**：
1. 在项目根目录创建 `.env` 文件
2. 添加您的 DeepSeek API Key 和 Tavily API Key
3. Tavily 提供每月 1000 次免费搜索额度，访问 https://tavily.com/ 注册获取

### 问题：为什么要更换搜索引擎？

**原因**：
- DuckDuckGo 在某些地区可能会出现连接超时或访问限制
- Tavily Search 是专为 AI 应用设计的搜索 API，更加稳定可靠
- Tavily 提供结构化的搜索结果，更适合 AI Agent 使用
- 免费额度足够个人学习和测试使用

## 注意事项

⚠️ **安全提醒**：
- 不要在代码中硬编码 API Key
- 不要将 `.env` 文件提交到 Git 仓库
- 妥善保管您的 API Key

## 许可证

本项目仅供学习和研究使用。
