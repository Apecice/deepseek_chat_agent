import os
import requests
from dotenv import load_dotenv
from typing import Dict, Any, List, TypedDict
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage
from langchain_community.tools import BaseTool

# 加载环境变量
load_dotenv()

# 定义状态类型
class AgentState(TypedDict):
    messages: List[BaseMessage]
    current_response: str

# 自定义 DeepSeek LLM 包装器
class DeepSeekLLM:
    def __init__(self):
        self.api_key = os.getenv("DEEPSEEK_API_KEY")
        self.base_url = os.getenv("DEEPSEEK_BASE_URL")
    
    def invoke(self, messages: List[BaseMessage]) -> AIMessage:
        """调用 DeepSeek API"""
        # 转换消息格式
        formatted_messages = []
        for msg in messages:
            if isinstance(msg, HumanMessage):
                formatted_messages.append({"role": "user", "content": msg.content})
            elif isinstance(msg, AIMessage):
                formatted_messages.append({"role": "assistant", "content": msg.content})
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        
        data = {
            "model": "deepseek-chat",
            "messages": formatted_messages,
            "temperature": 0.7,
            "max_tokens": 2048
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=data,
                timeout=30
            )
            response.raise_for_status()
            
            result = response.json()
            content = result["choices"][0]["message"]["content"]
            
            return AIMessage(content=content)
        except Exception as e:
            return AIMessage(content=f"抱歉，发生错误: {str(e)}")

# 创建简单的搜索工具（不使用容易出错的 DuckDuckGo）
class SimpleWebSearchTool(BaseTool):
    name: str = "web_search"
    description: str = "搜索网络获取最新信息。当需要查找实时信息、新闻或最新数据时使用此工具。"
    
    def _run(self, query: str) -> str:
        """执行搜索"""
        try:
            # 这里可以使用其他搜索API，或者简单的返回提示
            # 在实际项目中，你可以替换为 Google Search API、SerpAPI 等
            return f"搜索功能: 由于稳定性考虑，当前使用简化搜索。您查询的是: '{query}'。在实际部署中，可以集成稳定的搜索API。"
        except Exception as e:
            return f"搜索时出错: {str(e)}"

class DeepSeekLangAgent:
    def __init__(self):
        # 初始化 DeepSeek LLM
        self.llm = DeepSeekLLM()
        
        # 初始化工具
        self.search_tool = SimpleWebSearchTool()
    
    def should_use_search(self, state: AgentState) -> str:
        """决定是否需要使用搜索工具"""
        messages = state["messages"]
        last_message = messages[-1]
        
        # 检查用户消息中是否包含需要搜索的关键词
        search_keywords = ["搜索", "查找", "查询", "最新", "新闻", "什么是", "谁", "何时", "哪里", "how", "what", "when", "where"]
        if any(keyword in last_message.content.lower() for keyword in search_keywords):
            return "search"
        return "end"
    
    def generate_response(self, state: AgentState) -> Dict[str, Any]:
        """生成响应"""
        messages = state["messages"]
        
        # 调用 DeepSeek
        response = self.llm.invoke(messages)
        
        return {
            "messages": messages + [response],
            "current_response": response.content
        }
    
    def use_search_tool(self, state: AgentState) -> Dict[str, Any]:
        """使用搜索工具"""
        messages = state["messages"]
        last_message = messages[-1]
        
        # 使用搜索工具
        search_result = self.search_tool.run(last_message.content)
        
        # 创建增强的消息
        enhanced_message = HumanMessage(
            content=f"原始问题: {last_message.content}\n\n搜索到的信息: {search_result}\n\n请根据以上信息回答用户问题:"
        )
        
        return {
            "messages": messages + [enhanced_message],
            "current_response": search_result
        }
    
    def chat(self, message: str) -> str:
        """与代理对话（简化流程，无状态图）"""
        # 初始消息列表
        messages: List[BaseMessage] = [HumanMessage(content=message)]
        state: AgentState = {"messages": messages, "current_response": ""}

        # 判断是否需要搜索
        route = self.should_use_search(state)
        if route == "search":
            state = self.use_search_tool(state)  # 将搜索结果注入上下文

        # 生成最终回复
        final = self.generate_response(state)
        ai_text = final["current_response"]
        return ai_text if ai_text else "抱歉，没有生成响应。"

def main():
    # 检查 API Key
    if not os.getenv("DEEPSEEK_API_KEY"):
        print("错误：请先在 .env 文件中设置 DEEPSEEK_API_KEY")
        return
    
    # 创建代理
    agent = DeepSeekLangAgent()
    
    print("基于 LangChain 的 DeepSeek 代理已启动！")
    print("框架特性:")
    print("- 简化的条件路由（可选使用搜索工具）")
    print("- 自动判断是否需要搜索")
    print("输入 '退出' 结束对话")
    print("-" * 50)
    
    # 对话循环
    while True:
        try:
            user_input = input("你: ").strip()
            
            if user_input.lower() in ['退出', 'exit', 'quit']:
                print("对话结束，再见！")
                break
            
            if not user_input:
                continue
            
            # 获取响应
            response = agent.chat(user_input)
            print(f"DeepSeek: {response}")
            print("-" * 50)
            
        except KeyboardInterrupt:
            print("\n对话结束，再见！")
            break
        except Exception as e:
            print(f"发生错误: {e}")

if __name__ == "__main__":
    main()