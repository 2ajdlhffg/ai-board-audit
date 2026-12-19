# 模型可复现运行记录

真跑一次记一条 JSONL（`runs.jsonl`，一行一条），不许补记没跑过的。
多模型实测只计真跑通过的厂商；格式遵从失败也记，那是真数据。

每条字段：

```json
{"time": "2026-12-20T10:00:00+08:00", "vendor": "厂商", "model": "模型名",
 "version": "版本/档位", "channel": "宿主Agent会话/对话粘贴/API",
 "snapshot_sha256": "快照文件哈希", "pack_sha256": "讲解包哈希",
 "prompt_file": "records/prompts/xxx.md", "claims_file": "records/claims/xxx.json",
 "lecture_file": "records/lectures/xxx.md",
 "metrics": {"claims_total": 0, "fabricated": 0, "wrong_connections": 0,
             "component_coverage": 0, "refusals": 0},
 "verify_command": "python -m engine.cli verify snapshot.json records/claims/xxx.json",
 "notes": "格式遵从/截断/拒答情况如实写"}
```

回放：存档 claims + 快照跑 verify 即复现对账，不需要 EDA、密钥和网。
密钥只走环境变量，永不进仓库。同一块板同一份快照才进多模型对比表。
