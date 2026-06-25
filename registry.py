"""
Agent 能力注册与发现中心 — Capability-Driven Agent Orchestration

编排层不问"你叫什么名字"，问"你能干什么"。
"""

from typing import Any


class AgentRegistry:
    """Agent 能力注册与发现中心（单例）"""

    _instance: "AgentRegistry | None" = None

    def __init__(self):
        self._registrations: dict[str, dict[str, Any]] = {}
        self._breaker_states: dict[str, dict] = {}

    @classmethod
    def instance(cls) -> "AgentRegistry":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    # ── 注册 ──────────────────────────────────────────────

    def register(self, name: str, agent_instance: Any, capabilities: list[str] | None = None):
        """注册一个 Agent 实例，声明它能干什么"""
        self._registrations[name] = {
            "instance": agent_instance,
            "capabilities": capabilities or [],
        }
        print(f"  [Registry] ✓ 注册: {name} → 能力: {capabilities}")

    # ── 发现 ──────────────────────────────────────────────

    def discover(self, capability: str) -> list[tuple[str, Any]]:
        """按能力名称发现 Agent——不问你是谁，问你能不能干这个"""
        results = []
        cap_lower = capability.lower()
        for name, reg in self._registrations.items():
            for cap in reg["capabilities"]:
                if cap_lower in cap.lower():
                    results.append((name, reg["instance"]))
                    break
        return results

    def resolve_for_capability(self, capability: str) -> Any | None:
        """找到第一个能扛起这个任务的 Agent（前提是它没挂）"""
        for name, instance in self.discover(capability):
            if not self._breaker_states.get(name, {}).get("tripped", False):
                return instance
        return None

    # ── 熔断 ──────────────────────────────────────────────

    def record_failure(self, name: str):
        breaker = self._breaker_states.setdefault(name, {"failures": 0, "tripped": False})
        breaker["failures"] += 1
        if breaker["failures"] >= 3:
            breaker["tripped"] = True
            print(f"  [CircuitBreaker] ⛔ {name} 触发熔断（连续失败 3 次）")

    def record_success(self, name: str):
        self._breaker_states[name] = {"failures": 0, "tripped": False}

    def reset(self, name: str | None = None):
        if name:
            self._breaker_states.pop(name, None)
        else:
            self._breaker_states.clear()
