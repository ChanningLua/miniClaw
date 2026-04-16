# miniClaw

miniClaw 是一个双语 AI Agent 系统设计开源项目，公开部分聚焦可复用源码、workspace 模板和仓库维护基础设施，所覆盖的主题包括工具调用、上下文管理、路由、记忆、调度、韧性、可观测性与并发控制。

它不是某个现成框架的缩小复刻版，而是把 Agent 工程里的关键机制拆成一组可运行、可讲解、可改造的教学样例。

## 项目状态

miniClaw 是一个开源仓库，强调可读性、可实验性和双语文档组织方式。公开的 GitHub 版本只包含可复用源码与 workspace 资产，`sessions/` 下的 12 节课程内容不会随公开版本一起发布。

## 快速开始

```bash
# 克隆仓库
git clone <your-repo-url>
cd miniClaw

# 创建并激活虚拟环境
python3 -m venv .venv
source .venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 复制环境配置
cp .env.example .env
# 编辑 .env 填入你的 API Key

# 运行仓库健康检查
python3 scripts/repo_health_check.py
```

## 涵盖主题

- Agent Loop 如何由 `stop_reason` 和状态迁移驱动
- Tool Registry、消息通道、路由绑定如何组合成一个网关
- 上下文压缩、记忆检索、调度器设计之间如何协同
- 重试、保护、可观测性、并发控制如何逐层叠加

## 公开仓库范围

- 本仓库包含：workspace 模板、辅助脚本、环境示例和开源协作所需文件
- 本仓库不包含：`sessions/` 下的 12 节课程源码与讲义
- 公开仓库的目标：发布可复用的项目骨架，而不是完整课程内容

## 课程覆盖范围

完整课程覆盖以下主题：

- Agent Loop
- Tool Use
- Sessions and Context
- Channels
- Gateway and Routing
- Intelligence
- Heartbeat and Cron
- Delivery
- Resilience and Retry
- Protection
- Observability
- Concurrency

## 仓库健康度

仓库已经补齐公开维护常用的基础设施：

- `CONTRIBUTING.md`：贡献流程和评审预期
- `SUPPORT.md`：使用咨询与问题反馈入口
- `SECURITY.md`：安全漏洞的私下报告方式
- `.github/ISSUE_TEMPLATE/*` 与 `.github/pull_request_template.md`：统一 issue / PR 模板
- `.github/workflows/ci.yml` 与 `scripts/repo_health_check.py`：轻量自动检查

## 项目结构

```
miniClaw/
├── workspace/          # Agent 工作区配置（见下方说明）
│   ├── README.md      # 工作区架构指南
│   ├── SOUL.md        # Agent 人格定义
│   ├── IDENTITY.md    # 角色边界与能力范围
│   ├── TOOLS.md       # 工具注册表（含参数类型）
│   ├── BOOTSTRAP.md   # 加载序列规范
│   ├── USER.md        # 用户上下文模板
│   ├── AGENTS.md      # 多 Agent 协调规则
│   ├── HEARTBEAT.md   # 心跳检查协议
│   ├── MEMORY.md      # 持久记忆存储
│   ├── CRON.json      # 定时任务定义
│   └── skills/        # 自动发现的技能扩展
│       └── example-skill/SKILL.md
│
├── .env.example        # 环境配置模板
├── scripts/            # 仓库维护脚本
├── requirements.txt    # Python 依赖
├── README.md           # 英文版 README
├── README.zh.md        # 本文件
├── LICENSE             # MIT 许可证
├── CONTRIBUTING.md     # 贡献指南
├── CODE_OF_CONDUCT.md  # 社区行为准则
├── SECURITY.md         # 安全策略
└── CHANGELOG.md        # 版本历史
```

## 工作区（Workspace）

`workspace/` 目录是一个生产级 Agent 配置模板。它展示了如何用可组合的 Markdown 文件来构建 AI Agent 的"系统提示词"层。

**核心理念**：不使用单一的巨型系统提示词，而是采用分层加载链：

1. **SOUL.md** → 人格基础（语气、价值观、行为规则）
2. **IDENTITY.md** → 角色范围（Agent 能做什么、不能做什么）
3. **TOOLS.md** → 可用工具注册表
4. **BOOTSTRAP.md** → 结构自感知
5. **USER.md** → 用户级覆盖配置

补充模块（AGENTS.md、HEARTBEAT.md、MEMORY.md、CRON.json）在核心链之后加载。技能从 `skills/*/SKILL.md` 自动发现。

这种架构实现了：
- **关注点分离** — 每个文件负责行为的一个方面
- **分层覆盖** — 后加载的层可以覆盖先加载的层
- **模板化** — USER.md 使用 `{{PLACEHOLDER}}` 语法，按会话定制
- **可扩展** — 添加新的技能目录即可扩展能力

详见 [workspace/README.md](workspace/README.md) 完整架构指南。

## 环境要求

- Python 3.11+
- 依赖：anthropic, python-dotenv, websockets, croniter, python-telegram-bot, httpx

## 语言版本

- **中文**：根文档和部分 workspace 说明提供中文版本
- **英文**：根文档和部分 workspace 说明提供英文版本

## 开源协作

- Bug、课程修订、功能建议统一通过 issue 提交
- 中英文公开文档需要保持语义同步
- 提交 PR 前先运行 `python3 scripts/repo_health_check.py`
- 参与贡献前请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)、[SUPPORT.md](SUPPORT.md)、[SECURITY.md](SECURITY.md)

## 参与贡献

欢迎贡献！请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解贡献指南。

## 安全策略

请参阅 [SECURITY.md](SECURITY.md) 了解安全策略和漏洞报告方式。

## 行为准则

本项目遵循 Contributor Covenant [行为准则](CODE_OF_CONDUCT.md)。

## 更新日志

请参阅 [CHANGELOG.md](CHANGELOG.md) 了解版本历史。

## 许可

MIT — 详见 [LICENSE](LICENSE)
