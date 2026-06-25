"""
编排层（Supervisor）— 不关心 Agent 名字，只关心能力

编排层说"我需要 web_search"，注册中心自动匹配能干的 Agent。
"""

from registry import AgentRegistry
from workers import register_all


class Supervisor:
    """编排层——按能力分配任务，不问名字"""

    def __init__(self):
        self.registry = AgentRegistry.instance()

    def execute(self, task: str, capability: str) -> str:
        """分配任务：编排层只需要说"我要什么能力"，剩下的注册中心搞定"""
        print(f"\n[Supervisor] 任务: "{task}"")
        print(f"[Supervisor] 需要能力: {capability}")

        agent = self.registry.resolve_for_capability(capability)
        if agent is None:
            return f"❌ 没有 Agent 能处理能力: {capability}"

        result = agent.execute(task)
        return result

    def execute_failable(self, task: str, capability: str, agent_name: str) -> str:
        """演示熔断：指定 Agent 连续失败"""
        print(f"\n[Supervisor] 任务: "{task}"")
        print(f"[Supervisor] 需要能力: {capability}")

        agent = self.registry.resolve_for_capability(capability)
        if agent is None:
            return f"❌ 没有可用 Agent（可能已熔断）"

        result = agent.execute(task)

        # 模拟失败，触发熔断
        self.registry.record_failure(agent_name)
        return f"{result}\n  ⚠️ 但执行出错，已记录失败"


def demo_normal():
    """正常情况：按能力调度"""
    print("=" * 50)
    print("场景一：按能力调度（正常情况）")
    print("=" * 50)

    boss = Supervisor()
    tasks = [
        ("今天天气怎么样", "web_search"),
        ("写一个排序算法", "code_gen"),
        ("公司年报说了什么", "knowledge_qa"),
        ("画一只猫", "image_gen"),
    ]

    for task, cap in tasks:
        result = boss.execute(task, cap)
        print(f"  结果: {result}")


def demo_circuit_breaker():
    """熔断演示：Agent 连续失败后自动跳过"""
    print("\n" + "=" * 50)
    print("场景二：熔断机制（连续失败自动跳过）")
    print("=" * 50)

    boss = Supervisor()

    for i in range(5):
        result = boss.execute_failable(
            f"搜索第 {i+1} 次", "web_search", "search_agent"
        )
        print(f"  结果: {result}")

    # 第6次尝试——search_agent已被熔断，看是否会路由到其他能 web_search 的 Agent
    result = boss.execute("最后一次尝试搜索", "web_search")
    print(f"  结果: {result}")


def demo_no_match():
    """无匹配能力"""
    print("\n" + "=" * 50)
    print("场景三：请求不存在的能力")
    print("=" * 50)

    boss = Supervisor()
    result = boss.execute("翻译这段文字", "translation")
    print(f"  结果: {result}")


if __name__ == "__main__":
    register_all()
    demo_normal()
    demo_circuit_breaker()
    demo_no_match()
