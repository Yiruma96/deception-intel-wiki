---
title: "[sample] WinVBS_GuLoader_2026Dec_ItalianNewOrder_8628f125（2026-12-05 GuLoader意大利外贸新订单nuovo-ordine-000192884.vbs：与同日土耳其电汇回单同源混淆VBS+curl投放窃密器）"
category: 密码框诱导
platform: Windows/VBS
family: GuLoader
sha256: 8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24
archive_sha256: ee3f759fcf0ca967c4a496ebd926ba28ef3dcd46e268736e9334e5a54d7e197c
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8628f12552107ee2\8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.vbs"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_wscript_vbs_dropper
  - windows_lolbin_curl_stager
coercion_mechanisms:
  - italian_b2b_new_order_000192884_lure
evasion_techniques:
  - same_day_multilingual_it_tr_campaign_generator
  - 56_9kb_obfuscated_wscript_curl_vbs
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] WinVBS_GuLoader_2026Dec_ItalianNewOrder_8628f125（2026-12-05 GuLoader意大利外贸新订单nuovo-ordine-000192884.vbs：与同日土耳其电汇回单同源混淆VBS+curl投放窃密器）

> **一句话画像**：**2026-12-05** 与 Wave 30 土耳其电汇回单 `Havale dekontu.vbs`（`1eb7e8a3`）**同日并行投放**的意大利语外贸新订单实样 **`nuovo-ordine-000192884.vbs`**（56.9 KB）：复现完全相同的 `WScript.Shell + curl + CreateObject` 与提权混淆骨架，诱骗欧洲中小企业外贸接单人员双击后在内存注入 `GuLoader` 并展开 `AgentTesla`/`FormBook` 窃取企业邮箱与网银凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/VBS` / `GuLoader` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `nuovo-ordine-000192884.vbs` / `2026-12-05` / `56,944` 字节 |
| 文件形态 / 静态特征命中 | `vbs` / `script_obfuscation, uac_elevation, doc_or_finance_lure` |
| 本地解包实体路径 | [8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8628f12552107ee2/8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8628f12552107ee2\8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.vbs`) |
| 本地加密归档包（密码 `infected`） | [8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8628f12552107ee2e61bcfe29c968f6e5894cec8e2a461d6dbbbb7ab650cbc24.zip`) |
| 挂载主事件档案 | [[[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马]] |

## 2. 实际攻击手法与静态逆向实证

- **跨国多语种自动化商贸钓鱼实证**：同一天针对土耳其（电汇回单）与意大利（新采购订单）同步切换语种与单号投递同源 57 KB `GuLoader` VBS。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_wscript_vbs_dropper, windows_lolbin_curl_stager`
  - 诱导/胁迫机制：`italian_b2b_new_order_000192884_lure`
  - 规避与对抗特征：`same_day_multilingual_it_tr_campaign_generator, 56_9kb_obfuscated_wscript_curl_vbs`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：命中外贸订单主题 `.vbs` + 55–60 KB 混淆骨架 + `WScript.Shell`/`curl` 组合。
  - **HSDR（高敏行为识别）**：阻断 `wscript.exe` 调用 `curl` 下载加密载荷并反射注入 `GuLoader`。
  - **3B-Agent**：针对意大利语采购单据以 `.vbs` 脚本形态出现立即预警拦截。
