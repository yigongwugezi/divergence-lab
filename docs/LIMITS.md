# 已知问题与研究边界

| 问题 | 已有记录 | 如何复核 |
| --- | --- | --- |
| 生成成本随候选数上升 | 冻结 12 题的完整生成 token 增加 9.56% | [逐题用量](../evidence/frozen16-new12/usage)与[核算方法](../EVIDENCE.md) |
| 相同交付容量下的收益有限 | 24 题匹配容量对比未达到预设的 10% 增益门槛 | [匹配容量报告](research-202611/matched-cap-report.txt) |
| 精修可能损失好方案 | 显式缺口记录的精修试点未达到保留门槛，改动未合并 | [精修报告](research-202611/preservation-refinement-report.txt) |
| 命令行有中断记录 | R02、R04 经恢复完成，R01 外层超时留档 | [运行记录](../evidence/current16-cli)与[离线回放](../tools/check_local_replay.py) |
| 跨模型研究尚未完成 | 11 月 12 日批次停留在任务冻结与生成阶段 | [档案 06](ARCHIVE.md) 中 work/fresh-cross-model-delivery-20261112/CONTROL_STATE.json |
| 现场效果仍待评估 | 评审针对书面方案，生成和评审模型存在相关性 | [争议与局限案例](CASES.md)及[研究说明](review/项目说明.pdf) |

研究档案保留失败尝试、缺失判决、成对评审分歧及历史成本。在 manifest.csv 中检索 FAIL、INCOMPLETE、AUDIT、REPORT、PROTOCOL、FREEZE 可以定位原始记录。统计时请按任务去重，历史副本和相同任务的多轮评审会重复出现。
