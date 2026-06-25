"""
模拟 Worker Agent — 每个 Agent 声明自己能干什么

真实场景中，这里应该是 @agent 装饰器 + BaseAgent 继承，
demo 为了清晰只保留最小结构。
"""

from registry import AgentRegistry


class SearchAgent:
    """搜索 Agent — 能力: web_search"""

    def execute(self, task: str) -> str:
        return f"[搜索] 正在全网搜索: {task}"


class CodeAgent:
    """代码 Agent — 能力: code_gen, code_review"""

    def execute(self, task: str) -> str:
        return f"[编码] 正在生成代码: {task}"


class KnowledgeAgent:
    """知识库 Agent — 能力: knowledge_qa, document_analysis"""

    def execute(self, task: str) -> str:
        return f"[知识] 正在检索知识库: {task}"


class ImageAgent:
    """图片 Agent — 能力: image_gen"""

    def execute(self, task: str) -> str:
        return f"[图片] 正在生成图片: {task}"


def register_all():
    """一次性注册所有 Worker"""
    registry = AgentRegistry.instance()

    registry.register("search_agent", SearchAgent(), ["web_search", "search"])
    registry.register("code_agent", CodeAgent(), ["code_gen", "code_review", "programming"])
    registry.register("knowledge_agent", KnowledgeAgent(), ["knowledge_qa", "document_analysis", "qa"])
    registry.register("image_agent", ImageAgent(), ["image_gen", "image_generation"])
