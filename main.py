"""
Capability-Driven Agent Orchestration — 演示入口

运行方式:
    python main.py

看看编排层如何按能力调度 Agent，以及熔断机制如何自动跳过故障节点。
"""

from registry import AgentRegistry
from workers import register_all
from supervisor import demo_normal, demo_circuit_breaker, demo_no_match


def show_registry():
    """列出所有已注册的 Agent 及其能力"""
    registry = AgentRegistry.instance()
    print("\n📋 已注册 Agent 一览：")
    print("-" * 50)
    for name, reg in registry._registrations.items():
        caps = ", ".join(reg["capabilities"])
        print(f"  {name:20s} → [{caps}]")
    print("-" * 50)


if __name__ == "__main__":
    register_all()
    show_registry()
    demo_normal()
    demo_circuit_breaker()
    demo_no_match()
    print("\n✅ 演示完成")
