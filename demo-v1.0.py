"""
LangGraph State 定义
用于在图的节点之间传递和累积数据
"""
from typing import List, TypedDict
from langchain_core.messages import AnyMessage, AIMessage, HumanMessage
from langgraph.graph import StateGraph


class State(TypedDict):
    """
    LangGraph 状态定义
    
    定义结点间通讯的消息格式
    """
    messages: List[AnyMessage]  # 对话消息列表（自动追加）
    extra_field: int


def node(state: State):
    """
    节点函数定义
    """
    messages = state["messages"]
    new_messages = AIMessage("你好，我是AI节点")
    return {
        "messages": messages + [new_messages],
        "extra_field": 1
    }

if __name__ == "__main__":
    """
    测试节点函数
    """
    graph = StateGraph(State)
    graph.add_node(node)
    graph.set_entry_point("node")
    graph_build =graph.compile()

    # 先输出 Mermaid 文本（始终可用）
    print(graph_build.get_graph().draw_mermaid())

    # 再尝试生成 PNG（需 playwright 依赖）
    try:
        png_data = graph_build.get_graph().draw_mermaid_png()
        with open("graph.png", "wb") as f:
            f.write(png_data)
        print("流程图已保存为当前目录下的 graph.png 文件，请双击打开查看。")
    except Exception as e:
        print(f"PNG 生成失败: {e}")

    # ========== 调用工作流 ==========
    print("\n" + "=" * 50)
    print("调用工作流 invoke()")
    print("=" * 50)

    # 构造初始状态
    initial_state = {
        "messages": [HumanMessage("你好，我是人类节点")],
        "extra_field": 0
    }

    # 同步调用工作流
    result = graph_build.invoke(initial_state)

    # 打印结果
    print("\n--- 对话消息 ---")
    for msg in result["messages"]:
        print(f"[{msg.type}] {msg.content}")

    print(f"\n--- extra_field ---")
    print(f"extra_field = {result['extra_field']}")
