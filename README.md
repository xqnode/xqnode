# Hi，我是程序员青戈 👋

10 年开发经验，B 站 15 万+ 粉丝，专注于 **AI应用开发与 Agent 实战** 技术教学。

## 技术笔记与站点

教程、实战项目和面试题都整理在 **[青戈AI小栈](https://ai.codenice.cn/)**（含公开内容与进阶实战）：

- **[开发基础教程](https://ai.codenice.cn/tutorials)**：Python、HTTP、SQL、FastAPI 到大模型应用开发，配套可跑代码
- **[AI 应用开发面试题](https://ai.codenice.cn/interview)**：RAG、Agent、LangGraph、MCP 工程高频题与追问解析
- **企业级实战项目**：
  - **[电商数据分析 Agent 系统](https://ai.codenice.cn/courses/ecom-analysis-agent)**：LangGraph 多 Agent · SQLGlot AST 受约束 NL2SQL · 多模态 RAG · `interrupt()` 人工确认与幂等写库 · 全链路评测
  - **[智能供应链协同 Agent 平台](https://ai.codenice.cn/courses/supply-chain-agent)**：多模态单据解析 · LangGraph 跨时间长任务断点续跑 · 崩溃恢复与并发防重 · 权限隔离 MCP · 量化评测与降本
  - **[企业级 AI 知识库平台 AnchorKB](https://ai.codenice.cn/courses/anchorkb)**：混合检索 + GraphRAG + LLM Wiki + Agentic RAG · PDF 原页坐标溯源 · SQL 级权限硬隔离 · 量化评测与实时遥测
  - **[企业级 AI 网关平台 AegisGate](https://ai.codenice.cn/courses/ai-gateway)**：多模型路由与故障切备 · 流式在途名额公平调度 · PostgreSQL 跨进程预算账本 · 双层语义缓存与容量压测

## 开源 Agent Skills

零依赖本地运行，支持通过 `npx skills add xqnode/<repo> -g` 一键安装（兼容 Claude Code / Codex / Cursor / Antigravity）：

- **[agent-rag-preflight](https://github.com/xqnode/agent-rag-preflight)**：面向 AI Agent 与 RAG 应用的生产上线准入体检 Skill（两段式 AST 预扫 + 宿主语义复核 + 离线单文件 HTML 报告 · [3 大高星仓实审画廊](https://github.com/xqnode/agent-rag-preflight/blob/main/gallery/README.md)）
- **[ai-project-grill](https://github.com/xqnode/ai-project-grill)**：AI 应用工程化代码审计、简历逐句测谎与 L1→L3 模拟面试拷打 Skill
- **[gh-evidence](https://github.com/xqnode/gh-evidence)**：零依赖 GitHub 仓库发现与已合入 PR 工程取证 CLI / Skill
- **[tech-blog-writer](https://github.com/xqnode/tech-blog-writer)**：去 AI 味中文技术博文写作与机械体检 Skill

## 开源贡献

<!-- OSS-PRS:START -->
已向 **19** 个外部开源项目合入 **45** 个 PR（下表展示 Star 前 15 项目）：

| 开源项目 | Star | 已合入 PR |
| :--- | ---: | :--- |
| [farion1231/cc&#8209;switch](https://github.com/farion1231/cc-switch) | ★163.3k | [#10636](https://github.com/farion1231/cc-switch/pull/10636 "fix(toml): preserve valid TOML strings with adjacent smart quotes") |
| [career&#8209;ops&#8209;hq/career&#8209;ops](https://github.com/career-ops-hq/career-ops) | ★90.2k | [#8721](https://github.com/career-ops-hq/career-ops/pull/8721 "fix(hired-wall-build): prevent story double-escaping on rebuild and CRLF ledger loss") |
| [bytedance/deer&#8209;flow](https://github.com/bytedance/deer-flow) | ★86.7k | [#8983](https://github.com/bytedance/deer-flow/pull/8983 "fix(wizard): route MiniMax presets through PatchedChatMiniMax") · [#8966](https://github.com/bytedance/deer-flow/pull/8966 "fix(models): strip GPT-6 sampling params on all official OpenAI routes") |
| [zhayujie/CowAgent](https://github.com/zhayujie/CowAgent) | ★48.5k | [#4380](https://github.com/zhayujie/CowAgent/pull/4380 "fix(assets): ignore headings inside fenced code blocks in sort_sections") · [#4379](https://github.com/zhayujie/CowAgent/pull/4379 "fix(modelscope): close streaming responses on every exit and stop at [DONE]") · [#4354](https://github.com/zhayujie/CowAgent/pull/4354 "fix(knowledge): exclude symlinks, junctions, hidden entries, and dirs from graph and index") · [#4352](https://github.com/zhayujie/CowAgent/pull/4352 "fix(models): close Claude and Gemini streaming responses on every exit") 等 6 个 |
| [Yeachan&#8209;Heo/oh&#8209;my&#8209;claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode) | ★41.4k | [#5348](https://github.com/Yeachan-Heo/oh-my-claudecode/pull/5348 "fix(session): scan all project transcripts for named project filters in friction reports") |
| [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG) | ★41.3k | [#5252](https://github.com/HKUDS/LightRAG/pull/5252 "fix(gemini): mark token-limit stops on streamed answers") · [#5251](https://github.com/HKUDS/LightRAG/pull/5251 "fix(openai_responses): mark token-limit stops on streamed answers") · [#5196](https://github.com/HKUDS/LightRAG/pull/5196 "fix(api): close upstream LLM streams on disconnect and preserve cancellation semantics") · [#5186](https://github.com/HKUDS/LightRAG/pull/5186 "fix(zhipu): reject reasoning-only completions when enable_cot=True") 等 6 个 |
| [agentscope&#8209;ai/agentscope](https://github.com/agentscope-ai/agentscope) | ★37.9k | [#4737](https://github.com/agentscope-ai/agentscope/pull/4737 "fix(workspace): bypass proxy env vars in loopback gateway shim") · [#4560](https://github.com/agentscope-ai/agentscope/pull/4560 "fix(tracing): identify minimax provider from openai-compatible base_url") |
| [NandhaKishorM/laya](https://github.com/NandhaKishorM/laya) | ★36.5k | [#1686](https://github.com/NandhaKishorM/laya/pull/1686 "fix(ts): avoid argument spread overflow in encodeWithData") · [#1685](https://github.com/NandhaKishorM/laya/pull/1685 "fix(agno): forward task and lang_guess to remote decisions") |
| [Yeachan&#8209;Heo/oh&#8209;my&#8209;codex](https://github.com/Yeachan-Heo/oh-my-codex) | ★34.0k | [#4466](https://github.com/Yeachan-Heo/oh-my-codex/pull/4466 "fix(runtime): do not leak stale lifecycle_outcome into active run-state") |
| [jackwener/OpenCLI](https://github.com/jackwener/OpenCLI) | ★33.7k | [#3050](https://github.com/jackwener/OpenCLI/pull/3050 "fix(weibo): scope publish upload, text, and submit to the active compose modal") |
| [HKUDS/RAG&#8209;Anything](https://github.com/HKUDS/RAG-Anything) | ★25.8k | [#550](https://github.com/HKUDS/RAG-Anything/pull/550 "fix(token-budget): handle HTML row-header th cells and non-HTML table placeholders") · [#549](https://github.com/HKUDS/RAG-Anything/pull/549 "fix(video): preserve ASR model resolution in lazy audio_processor") |
| [HKUDS/DeepCode](https://github.com/HKUDS/DeepCode) | ★16.9k | [#418](https://github.com/HKUDS/DeepCode/pull/418 "fix(sessions): recognize persisted context notes when resuming a session") |
| [CursorTouch/Windows&#8209;MCP](https://github.com/CursorTouch/Windows-MCP) | ★13.2k | [#744](https://github.com/CursorTouch/Windows-MCP/pull/744 "fix(watchdog): actually wait between degraded UIA rebuilds") · [#743](https://github.com/CursorTouch/Windows-MCP/pull/743 "fix(powershell): combine escaped UTF-16 surrogate pairs in CLIXML output") |
| [zhukunpenglinyutong/jetbrains&#8209;cc&#8209;gui](https://github.com/zhukunpenglinyutong/jetbrains-cc-gui) | ★8.1k | [#2183](https://github.com/zhukunpenglinyutong/jetbrains-cc-gui/pull/2183 "fix(webview): preserve plus signs in file navigation paths") · [#2182](https://github.com/zhukunpenglinyutong/jetbrains-cc-gui/pull/2182 "fix(claude): keep confirmed incremental streams from flipping to snapshot mode") |
| [KKKKhazix/agent&#8209;autoloop](https://github.com/KKKKhazix/agent-autoloop) | ★7.6k | [#576](https://github.com/KKKKhazix/agent-autoloop/pull/576 "fix(http): reject empty or malformed card-link choice values") · [#575](https://github.com/KKKKhazix/agent-autoloop/pull/575 "fix(why): keep parent finish receipts out of child run timelines") · [#530](https://github.com/KKKKhazix/agent-autoloop/pull/530 "fix(status): count stopped retries with unreported usage") · [#529](https://github.com/KKKKhazix/agent-autoloop/pull/529 "fix(protocol): count started fields in Unicode code points") |

<details>
<summary>查看全部 19 个项目 / 45 条 PR 完整明细</summary>

- `2026-12-23` **[TanStack/ai](https://github.com/TanStack/ai)** [#2531](https://github.com/TanStack/ai/pull/2531) — fix(ai-a2ui): preserve parent values when deleting missing nested paths
- `2026-12-21` **[HKUDS/DeepCode](https://github.com/HKUDS/DeepCode)** [#418](https://github.com/HKUDS/DeepCode/pull/418) — fix(sessions): recognize persisted context notes when resuming a session
- `2026-12-20` **[jackwener/OpenCLI](https://github.com/jackwener/OpenCLI)** [#3050](https://github.com/jackwener/OpenCLI/pull/3050) — fix(weibo): scope publish upload, text, and submit to the active compose modal
- `2026-12-19` **[chandra447/pi-hermes-memory](https://github.com/chandra447/pi-hermes-memory)** [#333](https://github.com/chandra447/pi-hermes-memory/pull/333) — fix(standing): tighten /memory-pin subcommand parsing and budget/comment validation
- `2026-12-18` **[farion1231/cc-switch](https://github.com/farion1231/cc-switch)** [#10636](https://github.com/farion1231/cc-switch/pull/10636) — fix(toml): preserve valid TOML strings with adjacent smart quotes
- `2026-12-18` **[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)** [#331](https://github.com/haris-musa/excel-mcp-server/pull/331) — fix(calc): honor TRUE and FALSE form arguments in ROMAN
- `2026-12-18` **[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)** [#327](https://github.com/haris-musa/excel-mcp-server/pull/327) — fix(calc): keep all rows when TAKE omits row count
- `2026-12-17` **[agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope)** [#4737](https://github.com/agentscope-ai/agentscope/pull/4737) — fix(workspace): bypass proxy env vars in loopback gateway shim
- `2026-12-17` **[KKKKhazix/agent-autoloop](https://github.com/KKKKhazix/agent-autoloop)** [#576](https://github.com/KKKKhazix/agent-autoloop/pull/576) — fix(http): reject empty or malformed card-link choice values
- `2026-12-17` **[KKKKhazix/agent-autoloop](https://github.com/KKKKhazix/agent-autoloop)** [#575](https://github.com/KKKKhazix/agent-autoloop/pull/575) — fix(why): keep parent finish receipts out of child run timelines
- `2026-12-16` **[HKUDS/RAG-Anything](https://github.com/HKUDS/RAG-Anything)** [#550](https://github.com/HKUDS/RAG-Anything/pull/550) — fix(token-budget): handle HTML row-header th cells and non-HTML table placeholders
- `2026-12-16` **[HKUDS/RAG-Anything](https://github.com/HKUDS/RAG-Anything)** [#549](https://github.com/HKUDS/RAG-Anything/pull/549) — fix(video): preserve ASR model resolution in lazy audio_processor
- `2026-12-15` **[zhayujie/CowAgent](https://github.com/zhayujie/CowAgent)** [#4380](https://github.com/zhayujie/CowAgent/pull/4380) — fix(assets): ignore headings inside fenced code blocks in sort_sections
- `2026-12-15` **[zhayujie/CowAgent](https://github.com/zhayujie/CowAgent)** [#4379](https://github.com/zhayujie/CowAgent/pull/4379) — fix(modelscope): close streaming responses on every exit and stop at [DONE]
- `2026-12-15` **[HKUDS/LightRAG](https://github.com/HKUDS/LightRAG)** [#5252](https://github.com/HKUDS/LightRAG/pull/5252) — fix(gemini): mark token-limit stops on streamed answers
- `2026-12-15` **[HKUDS/LightRAG](https://github.com/HKUDS/LightRAG)** [#5251](https://github.com/HKUDS/LightRAG/pull/5251) — fix(openai_responses): mark token-limit stops on streamed answers
- `2026-12-15` **[zhukunpenglinyutong/jetbrains-cc-gui](https://github.com/zhukunpenglinyutong/jetbrains-cc-gui)** [#2183](https://github.com/zhukunpenglinyutong/jetbrains-cc-gui/pull/2183) — fix(webview): preserve plus signs in file navigation paths
- `2026-12-15` **[zhukunpenglinyutong/jetbrains-cc-gui](https://github.com/zhukunpenglinyutong/jetbrains-cc-gui)** [#2182](https://github.com/zhukunpenglinyutong/jetbrains-cc-gui/pull/2182) — fix(claude): keep confirmed incremental streams from flipping to snapshot mode
- `2026-12-15` **[KKKKhazix/agent-autoloop](https://github.com/KKKKhazix/agent-autoloop)** [#530](https://github.com/KKKKhazix/agent-autoloop/pull/530) — fix(status): count stopped retries with unreported usage
- `2026-12-15` **[KKKKhazix/agent-autoloop](https://github.com/KKKKhazix/agent-autoloop)** [#529](https://github.com/KKKKhazix/agent-autoloop/pull/529) — fix(protocol): count started fields in Unicode code points
- `2026-12-15` **[TanStack/ai](https://github.com/TanStack/ai)** [#2506](https://github.com/TanStack/ai/pull/2506) — fix(ai): strip cumulative content on unchanged contentGuardMiddleware delta chunks
- `2026-12-15` **[TanStack/ai](https://github.com/TanStack/ai)** [#2492](https://github.com/TanStack/ai/pull/2492) — fix(ai-opencode): abort the SSE subscription before disposing the session
- `2026-12-15` **[TanStack/ai](https://github.com/TanStack/ai)** [#2491](https://github.com/TanStack/ai/pull/2491) — fix(ai-grok-build): emit cumulative assistant text on streaming-json content chunks
- `2026-12-15` **[TanStack/ai](https://github.com/TanStack/ai)** [#2475](https://github.com/TanStack/ai/pull/2475) — fix(ai-vercel-compat): preserve reasoning providerMetadata from start and delta chunks
- `2026-12-14` **[zhayujie/CowAgent](https://github.com/zhayujie/CowAgent)** [#4354](https://github.com/zhayujie/CowAgent/pull/4354) — fix(knowledge): exclude symlinks, junctions, hidden entries, and dirs from graph and index
- `2026-12-14` **[NandhaKishorM/laya](https://github.com/NandhaKishorM/laya)** [#1686](https://github.com/NandhaKishorM/laya/pull/1686) — fix(ts): avoid argument spread overflow in encodeWithData
- `2026-12-14` **[NandhaKishorM/laya](https://github.com/NandhaKishorM/laya)** [#1685](https://github.com/NandhaKishorM/laya/pull/1685) — fix(agno): forward task and lang_guess to remote decisions
- `2026-12-14` **[CursorTouch/Windows-MCP](https://github.com/CursorTouch/Windows-MCP)** [#744](https://github.com/CursorTouch/Windows-MCP/pull/744) — fix(watchdog): actually wait between degraded UIA rebuilds
- `2026-12-14` **[CursorTouch/Windows-MCP](https://github.com/CursorTouch/Windows-MCP)** [#743](https://github.com/CursorTouch/Windows-MCP/pull/743) — fix(powershell): combine escaped UTF-16 surrogate pairs in CLIXML output
- `2026-12-14` **[NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator)** [#1070](https://github.com/NVIDIA/SkillEvaluator/pull/1070) — fix(tier1): scan TypeScript files for invisible Unicode characters
- `2026-12-14` **[TanStack/ai](https://github.com/TanStack/ai)** [#2478](https://github.com/TanStack/ai/pull/2478) — fix(ai-durable-stream): do not retry read('now') before the first control offset
- `2026-12-13` **[zhayujie/CowAgent](https://github.com/zhayujie/CowAgent)** [#4352](https://github.com/zhayujie/CowAgent/pull/4352) — fix(models): close Claude and Gemini streaming responses on every exit
- `2026-12-13` **[Yeachan-Heo/oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode)** [#5348](https://github.com/Yeachan-Heo/oh-my-claudecode/pull/5348) — fix(session): scan all project transcripts for named project filters in friction reports
- `2026-12-13` **[HKUDS/LightRAG](https://github.com/HKUDS/LightRAG)** [#5196](https://github.com/HKUDS/LightRAG/pull/5196) — fix(api): close upstream LLM streams on disconnect and preserve cancellation semantics
- `2026-12-13` **[HKUDS/LightRAG](https://github.com/HKUDS/LightRAG)** [#5186](https://github.com/HKUDS/LightRAG/pull/5186) — fix(zhipu): reject reasoning-only completions when enable_cot=True
- `2026-12-13` **[HKUDS/LightRAG](https://github.com/HKUDS/LightRAG)** [#5183](https://github.com/HKUDS/LightRAG/pull/5183) — fix(parser): flatten line breaks in MinerU HTML tables
- `2026-12-13` **[HKUDS/LightRAG](https://github.com/HKUDS/LightRAG)** [#5177](https://github.com/HKUDS/LightRAG/pull/5177) — fix(parser): guard SVG dimension parsing and pre-render pixel budget
- `2026-12-13` **[Yeachan-Heo/oh-my-codex](https://github.com/Yeachan-Heo/oh-my-codex)** [#4466](https://github.com/Yeachan-Heo/oh-my-codex/pull/4466) — fix(runtime): do not leak stale lifecycle_outcome into active run-state
- `2026-12-12` **[zhayujie/CowAgent](https://github.com/zhayujie/CowAgent)** [#4331](https://github.com/zhayujie/CowAgent/pull/4331) — fix(vision): route OpenAICompatibleBot.call_vision through _get_http_client and fix LinkAIBot config
- `2026-12-12` **[zhayujie/CowAgent](https://github.com/zhayujie/CowAgent)** [#4330](https://github.com/zhayujie/CowAgent/pull/4330) — fix(skills): reject skill names resolving to the skills root
- `2026-12-10` **[NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator)** [#1071](https://github.com/NVIDIA/SkillEvaluator/pull/1071) — fix(security): collapse internal whitespace in shell allow-rule risk checks
- `2026-12-07` **[career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops)** [#8721](https://github.com/career-ops-hq/career-ops/pull/8721) — fix(hired-wall-build): prevent story double-escaping on rebuild and CRLF ledger loss
- `2026-12-07` **[bytedance/deer-flow](https://github.com/bytedance/deer-flow)** [#8983](https://github.com/bytedance/deer-flow/pull/8983) — fix(wizard): route MiniMax presets through PatchedChatMiniMax
- `2026-12-07` **[agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope)** [#4560](https://github.com/agentscope-ai/agentscope/pull/4560) — fix(tracing): identify minimax provider from openai-compatible base_url
- `2026-12-05` **[bytedance/deer-flow](https://github.com/bytedance/deer-flow)** [#8966](https://github.com/bytedance/deer-flow/pull/8966) — fix(models): strip GPT-6 sampling params on all official OpenAI routes

</details>
<!-- OSS-PRS:END -->

---

[青戈AI小栈](https://ai.codenice.cn/) · [B 站：程序员青戈](https://space.bilibili.com/402779077) · 微信公众号：程序员青戈
