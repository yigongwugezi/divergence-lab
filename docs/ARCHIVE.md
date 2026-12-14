# 研究档案目录

[下载归档版](https://github.com/yigongwugezi/divergence-lab/releases/tag/archive-20261214) · [校验值](../SHA256SUMS) · [研究综述](review/项目说明.pdf) · [相关文献](review/研究工作与相关文献.html) · [论点与证据](review/CLAIM_EVIDENCE.txt) · [来源记录](review/THIRD_PARTY_NOTICES.md)

## 按主题下载

每个 ZIP 可以单独打开。同一主题下的所有 ZIP 合起来覆盖该主题的公开内容。先解压 manifest.zip，在 CSV 中搜索文件名、任务编号或下表的关键词，archive 列给出对应压缩包。

| 编号 | 内容 | 检索线索 |
| --- | --- | --- |
| 01 | 原型、冻结基线、独立复核、交接材料与安装测试 | early、baseline、handoff、packaged-validation |
| 02 | M11 至 M17、文献笔记与计划 | milestones、deepread、FINAL_REPORT |
| 03 | 便携包、各候选版本、图表、发布素材、报名样稿 | outputs、candidate16、competition |
| 04 | M18 至 M23 和多轮研究记录 | research-team、m23-external-fair-pilot |
| 05 | 10 月对照实验、复现、对比报告与强提示研究 | completion-study、strong-prompt-program |
| 06 | 11 月迭代、跨模型实验、筛选与负面结果 | matched-cap、fresh-cross-model、preservation |
| 07 | 算法设计、程序评测、消融与预算对照 | paper-route-sprint、PAPER_ARGUMENT、large_transfer |
| 08 | 12 月评估材料、代码索引、证据副本与制图文件 | project-reading-audit、research-review |

## 校验并恢复

在仓库根目录用 GitHub CLI 下载附件，或手动把全部 ZIP 放入 downloads 目录。验证工具使用 Python 3.10 以上版本的标准库。

```sh
gh release download archive-20261214 --dir downloads
python tools/restore.py downloads
```

执行 `python tools/restore.py downloads --extract restored` 可在校验时解压到新目录。153,316 个文件条目共约 2.32 GB，建议预留 5 GB 空间。Windows 建议使用短路径。源码 ZIP 与 git clone 包含工具和精选证据。

早期压缩包展开为以 `.zip!` 结尾的目录。同一内容可能出现在多个交付版本中。USER_HOME、OWNER、PROJECT_AUTHOR 和 ORGANIZATION 等占位符可按需替换。旧报告中的摘要用于追溯原始试验，当前内容请用 manifest.csv 校验。历史实验脚本可能依赖旧路径、模型与运行环境，请先审查代码和配置，在独立目录中使用。主仓库的 .agents/skills/divergence-lab-unified 是当前安装入口。

## 配套资料

inventory.zip 记录外部资源、运行诊断、已展开的容器、缓存和移除的个人预览件。上游数据、部分第三方源码、依赖和运行诊断单独保管。可查阅 05 中的 paper-reproduction/DOWNLOADS.json 及 07 中的 external_trajectories/SOURCE.json，按上游条件取得数据。MIT 许可适用于项目原创代码与文档，外部素材和论文保留各自权利。
