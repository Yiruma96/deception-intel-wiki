---
title: "[sample] APT_Gamaredon_2025Dec_GamaWiperLoaderVBS_695943de（2025-12-19 俄Gamaredon APT GamaWiper-Loader VBS实样：26.2KB定制HTTP请求头校验+碎片拼接多态加载器）"
category: APT攻击
platform: Windows/VBS
family: Gamaredon-GamaWiper
sha256: 695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78
archive_sha256: 36816621a12e84f7acf31ebabae8345aec89c08342fc060aa897f1f3c95c48e3
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\695943de9ea405a9\695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.vbs"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_wscript_apt_wiper_loader
  - http_header_gated_c2_delivery
coercion_mechanisms:
  - ukrainian_official_document_lnk_or_archive_lure
evasion_techniques:
  - custom_setrequestheader_c2_filtering
  - polymorphic_26kb_chunked_vbs_generator
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] Gamaredon借伪装公文LNK快捷方式与远程模板Word诱饵攻击乌政军.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
---

# [sample] APT_Gamaredon_2025Dec_GamaWiperLoaderVBS_695943de（2025-12-19 俄Gamaredon APT GamaWiper-Loader VBS实样：26.2KB定制HTTP请求头校验+碎片拼接多态加载器）

> **一句话画像**：**2025-12-19** 捕获的 **Gamaredon** 破坏性擦除/加载分支 **`gamawiper-loader`** 实样 `loader.vbs`（26.2 KB）：与 `pterodo.vbs`（`7e370c8d`）共享同一套碎片拼接 + 死代码穿插多态生成器，且显式调用 `setRequestHeader` 向 C2 附加定制筛选请求头（用于服务端区分真实乌克兰目标与外部研究沙箱），通过筛选后下发二阶段间谍或破坏性载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Windows/VBS` / `Gamaredon-GamaWiper` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `loader.vbs` / `2025-12-19` / `26,235` 字节 |
| 文件形态 / 静态特征命中 | `vbs` / `createobject` |
| 本地解包实体路径 | [695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.vbs](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/695943de9ea405a9/695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\695943de9ea405a9\695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.vbs`) |
| 本地加密归档包（密码 `infected`） | [695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.zip`) |
| 挂载主事件档案 | [[[APT] Gamaredon借伪装公文LNK快捷方式与远程模板Word诱饵攻击乌政军]] |

## 2. 实际攻击手法与静态逆向实证

- **服务端 HTTP 头门控防沙箱**：`setRequestHeader` 传入动态构造标识，使外部未携带合法上下文的爬虫无法复现二阶段载荷，凸显端侧结合行为链阻断的重要性。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_wscript_apt_wiper_loader, http_header_gated_c2_delivery`
  - 诱导/胁迫机制：`ukrainian_official_document_lnk_or_archive_lure`
  - 规避与对抗特征：`custom_setrequestheader_c2_filtering, polymorphic_26kb_chunked_vbs_generator`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：基于 Gamaredon 碎片拼接与死代码插花结构特征直接命中，不受变量名随机化影响。
  - **HSDR（高敏行为识别）**：拦截 `wscript.exe` 携带异常自定义 HTTP 头外联未知动态域并释放二阶段载荷。
