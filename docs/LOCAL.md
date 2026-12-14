# 换到自己的电脑上

在仓库根目录打开 Codex，直接点名 `$divergence-lab-unified` 并描述任务。

> 设计一个社区维修预约流程。每周两名志愿者，需要照顾没有智能手机的居民。给出几种不同原理的做法，各附一个可撤回的小实验。

接着输入“继续拓展”或“精修第一条”。独立生成使用本机的 Codex CLI 和自己的登录，可能产生用量。

## 离线检查

在根目录使用 Python 3.10 或更高版本执行下列命令。Windows 可将 python 换成 py。三项检查只使用标准库和存档数据。

```sh
python tools/check_local_replay.py
python tools/check_evidence.py
python tools/check_evidence.py new12
```

第一项检查任务隔离、续写、模式切换和新进程恢复。后两项分别核对 31 道开发题和 12 道冻结新题的文件与历史判决。[题目索引](../evidence/frozen16-new12/TASKS.json)和[评审记录](../evidence/frozen16-new12/tasks)可逐题阅读。

## 带入个人输入

1. 在根目录新建 local 文件夹，把[示例](../examples/task.json)复制到 local/task.json。修改目标、限制、资源和期望结果。
2. 在终端执行 `codex --version`，确认本机 CLI 可用且已登录。模型会收到任务内容，请先检查输入。
3. 使用以下命令生成第一轮方案和续写。

```sh
python .agents/skills/divergence-lab-unified/scripts/run.py start local/task.json
python .agents/skills/divergence-lab-unified/scripts/run.py expand local/task.json
```

将 expand 换成 refine 可精修，save 可试用节省独立生成的流程。可在末尾附加 `--model` 和本机可用的模型名。相同任务的 start 会复用已有结果，任务内容变化后重新开始。

## 个人数据

题目、笔记和素材可放在 local 目录。方案和续写状态保存在 `.agents/skills/divergence-lab-unified/state/`。换电脑时可私下迁移这两个目录。Git 默认忽略这些目录以及常用凭据文件。登录信息由本机管理，提交前用 `git status --short` 复查文件清单。

需要改提示词时，建议先复制 Skill 再修改 references。原始版本的文件摘要由 VERSION.json 固定，修改后离线证据检查会报告差异。
