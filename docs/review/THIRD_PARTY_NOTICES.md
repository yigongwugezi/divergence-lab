# 方法借鉴与许可记录

Skill 运行时独立编写，未并入第三方实质性代码或 Skill 正文。
M0（2026-10-12）仅阅读来源；后续研究已运行部分上游流程与 GPT 适配，
不能继续概括为“未执行第三方脚本”。研究源码副本与运行记录不属于 Skill
运行依赖；M0 阅读缓存位于忽略的 `work/sources/`，后续位置见来源审计。
当前公开版本的原创部分采用 MIT 许可。外部材料按各自许可使用。

- [ADHD](https://github.com/UditAkhourii/adhd)：已读取 LICENSE，MIT。
  借鉴生成／评价分离与机制聚类；没有采用禁止常规答案、固定加权分数。
  M23 已运行固定原引擎的 GPT 传输适配，未复现原生 Claude SDK。
- [cc-tree](https://github.com/skymanbp/cc-tree)：已读取 LICENSE，MIT。
  借鉴分支、持久化及来源组织；没有采用默认无限探索或禁止未完成叶子。
  M5 有限轮原生尝试已落盘报告但被硬停，不能算完整有效运行。
- [IDEAgent](https://github.com/declare-lab/IDEAgent)：已分节阅读论文和固定源码。
  M0 的 LICENSE 请求 404 保留；M5 发现同 commit 的 pyproject.toml 声明 MIT，
  完整 copyright／许可通知仍待补齐，不能把元数据声明当成完整许可文件。
- [Verbalized Sampling](https://arxiv.org/abs/2510.01171)、
  [QDAIF](https://arxiv.org/abs/2310.13032) 和
  [IDEAgent 论文](https://arxiv.org/abs/2607.22375)：M0 仅摘要与版本；
  M3 已阅读正文中的方法／评价等指定部分，不声称全文逐字精读。
  M23 已执行固定 VS 提示模板的 GPT 适配，未复现作者完整论文基准。
- [CreativeDC 所在论文](https://arxiv.org/abs/2512.23601)：本记录仍只有
  M0 摘要／版本证据。各来源的方法启发和局部运行不继承论文效果结论。
- [OpenAI Skill 文档](https://developers.openai.com/codex/skills/) 与
  [Agent Skills specification](https://agentskills.io/specification)：格式参照。

具体访问位置、commit、版本、证据和限制见 `01-origins/early/docs/SOURCE_AUDIT.md`。

