# Capability-Driven Agent Orchestration Demo

**编排层不问"你叫什么名字"，问"你能干什么"。**

## 一句话

一个极简的 Agent 编排模式演示——用注册中心按能力匹配 Agent，而不是硬编码名字。

## 相比传统方案

| 传统（按名字调度） | 本方案（按能力调度） |
|---|---|
| `if task == "search": call search_agent` | `discover("web_search")` |
| 加 Agent 要改路由表 | 加 Agent 只需注册新能力 |
| Agent 挂了手动处理 | 熔断器自动跳过 |
| 编排逻辑和 Agent 列表耦合 | 编排层只认能力，不认名字 |

## 快速运行

```bash
python main.py
```

你会看到三个场景：
1. **按能力调度** — 编排层说"我需要 web_search"，注册中心自动找到能干的 Agent
2. **熔断机制** — Agent 连续失败 3 次后自动熔断，编排层跳过它找备用
3. **无匹配** — 请求不存在的能力，优雅降级

## 架构

```mermaid
graph TD
    subgraph "传统方案（按名字调度）"
        A[编排层] -->|"调用 search_agent"| B[SearchAgent]
        A -->|"调用 code_agent"| C[CodeAgent]
        A -->|"调用 knowledge_agent"| D[KnowledgeAgent]
        B -.->|硬编码名字| A
    end

    subgraph "本方案（按能力调度）"
        E[编排层] -->|"需要 web_search"| F[AgentRegistry]
        F -->|"发现"| G[SearchAgent]
        E -->|"需要 code_gen"| F
        F -->|"发现"| H[CodeAgent]
        E -->|"需要 knowledge_qa"| F
        F -->|"发现"| I[KnowledgeAgent]
        G -.->|"声明 capability: web_search"| F
        H -.->|"声明 capability: code_gen"| F
    end
```

## 文件结构

```
capability-orchestration-demo/
├── registry.py    # 注册中心（核心 60 行）
├── workers.py     # Worker Agent 定义（声明各自能力）
├── supervisor.py  # 编排层（按能力分配任务 + 熔断演示）
├── main.py        # 入口
└── README.md
```

## 背景

这个 demo 是从 [MyAgentAI](https://github.com/217created/myagent-ai) 项目中提炼出来的核心设计模式——一个 2.5 万行的多 Agent 编排系统，最终冻结提炼出 120 行最有价值的设计模式。

详细故事见博客：[我冻结了上万行项目，只提炼了 120 行设计模式]()
