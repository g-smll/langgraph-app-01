"""
Annotated 对比示例：无 Reducer vs 有 Reducer
两个节点分别返回 counter，看合并结果的差异
"""
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END

# ========= 1. 不使用 Annotated（普通 TypedDict）========
class StateWithout(TypedDict):
    counter: int

def node_a_1(state):
    return {"counter": 5}

def node_b_1(state):
    return {"counter": 3}

graph1 = StateGraph(StateWithout)
graph1.add_node("a", node_a_1)
graph1.add_node("b", node_b_1)
graph1.add_edge(START, "a")
graph1.add_edge("a", "b")
graph1.add_edge("b", END)

print("=" * 40)
print("[无 Annotated] 覆盖模式")
print("=" * 40)
result1 = graph1.compile().invoke({"counter": 0})
print(f"初始 counter=0 -> 经过节点a、b -> 最终 counter = {result1['counter']}")
print("节点a 返回 5，但被节点b 的 3 覆盖了！")

# ========= 2. 使用 Annotated + operator.add（累加）========
class StateWith(TypedDict):
    counter: Annotated[int, operator.add]

def node_a_2(state):
    return {"counter": 5}

def node_b_2(state):
    return {"counter": 3}

graph2 = StateGraph(StateWith)
graph2.add_node("a", node_a_2)
graph2.add_node("b", node_b_2)
graph2.add_edge(START, "a")
graph2.add_edge("a", "b")
graph2.add_edge("b", END)

print()
print("=" * 40)
print("[使用 Annotated[int, operator.add]] 累加模式")
print("=" * 40)
result2 = graph2.compile().invoke({"counter": 0})
print(f"初始 counter=0 -> 经过节点a、b -> 最终 counter = {result2['counter']}")
print("节点a 返回 5 + 节点b 返回 3 = 8，正确累加！")