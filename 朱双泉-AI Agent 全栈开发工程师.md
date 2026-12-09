# 朱双泉｜AI Agent 应用开发工程师

上海｜13701777868｜[a13701777868@gmail.com](mailto:a13701777868@gmail.com)\
GitHub：[https://github.com/coderZsq](https://github.com/coderZsq) ｜ MKC：[https://github.com/coderZsq/mkc](https://github.com/coderZsq/mkc)\
华东理工大学｜计算机科学与技术｜本科｜学士学位\
11 年软件研发经验｜近 3 年 LLM 应用与 AI Agent 工程实践｜随时到岗

---

## 核心技术能力

**AI Agent 与 Workflow**

- 熟练使用 LangGraph、LangChain 构建 Agent Workflow，具备意图识别、条件路由、状态管理、多步任务编排及工具调用实践经验。
- 掌握 Tool Calling、MCP、SSE、Tool Message Protocol，具备 Agent 与外部工具、业务系统集成经验。
- 具备 Agent 执行目标集成、任务上下文管理及权限治理实践经验。

**RAG 与知识工程**

- 熟悉文档解析、文本清洗、Chunk 切分、Embedding、关键词检索、向量检索及混合检索。
- 具备企业知识库建设、Top-K 召回优化、引用溯源及检索质量评估经验。
- 熟悉 Milvus、LlamaIndex，具备 PDF、OCR、音频转写等多媒体知识处理实践。

**AI Memory 与上下文治理**

- 具备个人记忆系统设计与研发经验，涉及 Actor、Activity、Entity、Project 多维知识建模。
- 熟悉 Evidence 溯源、Memory Claim 管理、记忆冲突处理、版本管理及生命周期治理。
- 具备 Task、Thread、Artifact 任务上下文模型及读取、保存、学习、披露、执行权限治理实践。

**后端与跨端开发**

- 后端语言：Java、Python；熟悉 Go。
- 后端框架：Spring Boot、Flask、Gin、Celery。
- 客户端与跨端：Flutter、Dart、Swift、SwiftUI，具备 iOS、Android、HarmonyOS、macOS 开发经验。
- 前端技术：TypeScript、JavaScript、Vue、React、Node.js。
- 数据技术：MySQL、Redis、Milvus、MinIO。

**工程化与 AI Coding**

- 具备异步任务处理、SSE 流式交互、自动化测试及 LLM-as-Judge 评测实践。
- 具备 Docker、Kubernetes、OpenTelemetry、Prometheus 工程实践经验。
- 熟练使用 Codex、Claude Code 等 AI Coding 工具，将 AI 辅助开发融入研发流程，研发效率提升 40%+。

---

## 工作经历

### 群忆智能科技（上海）有限公司｜AI 全栈工程师

**2026.08–2026.11**

**项目：Personal Memory Bank｜个人记忆库（macOS 应用）**

参与个人记忆库产品研发，负责 macOS 客户端及核心记忆管理相关模块，围绕个人知识沉淀、Agent 上下文管理、任务执行与权限治理，构建可追溯、可管理的个人记忆系统。

- **客户端与分层架构：** 基于 SwiftUI 开发 macOS 原生客户端，使用 Swift Package 抽离核心领域模型、记忆治理及 Connector Contracts，集成 Pi Harness 作为 Agent 执行层，结合 LLM、RAG、MCP 构建个人记忆与 Agent 工作能力。
- **知识建模与溯源：** 设计 Actor、Activity、Entity、Project 四类知识维度，将 Evidence 与 Memory Claim 分离管理，实现记忆来源追溯及知识关联。
- **记忆生命周期治理：** 实现记忆有效性管理、冲突处理、版本管理、修正、撤回及删除机制；编写并维护 120+ 个单元测试用例，覆盖核心状态转换及边界场景。
- **任务上下文管理：** 设计 Task、Thread、Artifact 三类核心对象，支持任务规划、上下文管理、产物版本、审批请求、执行凭证及应用重启后的任务恢复；明确任务产物与长期记忆、Evidence 之间的边界。
- **权限治理：** 设计读取、保存、学习、披露、执行五类权限控制，采用 Fail-Closed 原则，在权限不明确时默认拒绝操作。
- **Agent 执行目标集成：** 统一适配 Codex CLI、Claude Code、GitHub Copilot CLI、Hermes Agent 四类执行目标，通过 MCP、CLI 子进程及协议适配方式进行集成。
- **Connector 体系：** 设计 Sources / Destinations Connector 接口，支持外部信息导入与执行目标适配；实现 Browser Extension 预读取权限检查及 Receipt 记录，支持飞书只读数据导入。

### 上海傲文网络技术有限公司｜Dev Leader

**2023.05–2026.06**

**项目：Volvo 汽车 App｜小沃智能顾问**

Volvo 汽车官方 App 内的智能顾问产品，从 0 到 1 建设并持续迭代。在 SA 牵头的整体技术架构下，与多条业务线 Dev Leader 协同推进项目，负责所在业务线的核心技术方案设计与研发交付。

产品依托 Volvo 汽车官方 App，面向百万级车主用户群体提供智能顾问服务。项目累计迭代 15+ 个版本，累计服务十万级车主，日均处理数万次对话，覆盖 12+ 核心汽车业务场景。

- **Agent Workflow：** 基于 LangGraph 构建 Agent 工作流，完成意图识别、条件路由、上下文管理、知识检索、工具执行及结果整合，核心意图识别准确率达到 92%+。
- **企业级 RAG：** 负责企业知识库检索链路建设，覆盖文档解析、切片、索引、关键词检索、向量检索、混合检索及引用溯源；通过检索策略优化，Top-K 召回命中率提升约 20%，引用准确率达到 95%+。
- **Tool Calling：** 实现 Agent 与业务工具的调用链路，支持工具参数传递、请求执行、结果回传及异常处理，覆盖经销商选择、预约表单、人工转接等业务场景。
- **流式交互：** 基于 SSE 实现模型流式文本、知识引用及工具事件传输，TTFT P95 控制在 1200ms 以内。
- **多端交付：** 基于 Flutter 开发跨端客户端，支持 iOS、Android、HarmonyOS 多端业务交付，打通 Agent 服务与移动端交互链路。

### 深圳市法本信息技术股份有限公司｜大前端工程师

**2022.01–2023.04**

**项目：飞凡汽车 App｜车控端**

- 基于 Flutter、Dart 参与飞凡汽车 App 车控端研发，负责车辆状态展示、远程控制等客户端功能开发。
- 参与远程空调、充电管理、OTA 等车控功能实现，完成用户操作交互、控制指令下发及执行结果反馈，打通车控功能的客户端交互链路。

### 上海健一网大药房连锁经营有限公司｜全栈开发工程师

**2015.07–2021.12**

**项目：华润通会员商城**

- 基于 Java、Spring Boot、MySQL 参与会员商城业务系统建设，负责会员、商品、订单等核心业务模块的后端开发与接口实现。
- 参与 App、小程序及 H5 多端业务研发，协同完成业务接口与客户端功能交付，具备从后端业务逻辑到多端应用的全栈开发经验。

---

## 个人开源项目

### MKC｜Multimedia AI Knowledge Companion

**2026.07**

GitHub：[https://github.com/coderZsq/mkc](https://github.com/coderZsq/mkc)

独立设计并研发的多媒体 AI 知识助手，采用 Flutter Client、Go Gateway、Python AI Service 三层架构，实现多媒体内容处理、知识检索、Agent 工作流及流式问答。

- **三层系统架构：** 设计 Flutter、Go、Python 三层架构。Flutter 负责交互、上传、任务及问答引用；Go Gateway 负责认证、上传、会话与消息接口、业务请求及 SSE 转发；Python 服务负责多媒体处理、AI 任务、检索与 Agent Workflow。
- **Agent Workflow：** 基于 LangGraph StateGraph 设计七类节点：Intent、Retrieve、Summarize、QA、Compare、Generate、Validate，通过条件路由与状态传递组织不同类型的任务执行。
- **多媒体处理：** 实现音频转写、PDF 解析、OCR 兜底、文本清洗、Chunk 切分及向量化，构建多媒体知识处理链路。
- **RAG 检索：** 基于 Milvus 实现向量检索与混合检索，支持问答引用溯源；针对音频内容保留时间戳，针对 PDF 内容保留页码信息。
- **异步与流式交互：** 使用 Celery、Redis 构建异步任务处理机制，通过 SSE 实现任务进度反馈及增量回答。
- **效果评估：** 构建 200+ 条多模态评测样本，结合 LLM-as-Judge 对核心问答效果进行评估，评测通过率达到 88%+。
- **工程化实践：** 使用 Docker 组织多服务开发环境，实践 OpenTelemetry、Prometheus 可观测性建设，并配置 Kubernetes 本地开发环境。

**技术栈：** Flutter、Dart、Go、Gin、GORM、Python、Flask、Celery、LangGraph、LlamaIndex、MySQL、Redis、MinIO、Milvus、Docker、Kubernetes、OpenTelemetry、Prometheus。
