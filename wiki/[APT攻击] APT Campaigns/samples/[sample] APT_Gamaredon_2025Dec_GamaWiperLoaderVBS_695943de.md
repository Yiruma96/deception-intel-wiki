---
title: "[sample] APT_Gamaredon_2025Dec_GamaWiperLoaderVBS_695943de（2025-12-19 俄Gamaredon APT GamaWiper-Loader VBS实样：26.2KB定制HTTP请求头校验+碎片拼接多态加载器）"
category: APT攻击
platform: Windows
family: Gamaredon-GamaWiper
sha256: 695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78
archive_sha256: 36816621a12e84f7acf31ebabae8345aec89c08342fc060aa897f1f3c95c48e3
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\695943de9ea405a9\\695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["wscript_vbs_loader", "http_header_gated_c2", "chunked_string_reconstruction"]
coercion_mechanisms: ["upstream_lure_unverified_in_bytes"]
evasion_techniques: ["randomized_identifiers_and_dead_code", "split_string_reconstruction", "custom_request_header_gating"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Gamaredon借伪装公文LNK快捷方式与远程模板Word诱饵攻击乌政军.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Gamaredon借伪装公文LNK快捷方式与远程模板Word诱饵攻击乌政军.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 中仅见随机标识符、碎片拼接与死代码插花，无家族唯一常量/明文 C2/固定哈希片段，静态字串与图谱签名对多态 VBS 不可靠，故诚实剔除 SG 层，仅保留行为链可解的 HSDR 与 3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/695943de9ea405a9/695943de9ea405a950d6371dfebaeb85b4e984c7770c55705e12f2b535d3cf78.vbs)

**实证复核摘要**：本样本经字节核验为 26,235 字节的纯文本 VBS 脚本，采用随机标识符、字符串分片拼接与 Rnd/Loop 死代码插花构造多态外壳，最终经 ExecuteGlobal 执行运行时还原的代码，并调用 setRequestHeader 等 MSXML/ADODB 方法，符合『脚本加载器/投递器』的行为画像。但 ground_truth 提取的 URL 列表为空、无密码输入框特征，明文 C2 端点、二阶段载荷以及所谓 GamaWiper 破坏性擦除能力均无法从现有字节证实；乌克兰公文 LNK/压缩包诱饵亦属父事件上下文而非本文件内证。因此原 MD 的家族破坏性分支定性、诱导机制与 SG 可命中结论应降级改写，端侧应聚焦 wscript 启动脚本宿主后经 ADODB.Stream 落盘并 ExecuteGlobal 的行为链拦截，而非依赖静态字串签名。

**本地磁盘实测证据锚点**：
- 文件为纯文本 VBS（magic=`6f6e206572726f72` 即 "on error"），实测 26,235 字节，SHA-256 与报告一致；首段即以 `on error resume next` 开启全局错误吞噬，随后为随机命名的对象调用。
- 字节中可见 `adodb` + `[.]str` + `eam` 分片拼接、`Int((UBound(...)+1)*Rnd())` 随机索引取值与 `Loop` 死代码插花，尾部以 `ExecuteGlobal(latchKO5)` 执行运行时拼装出的代码，构成典型多态加载器结构。
- 出现 `[.]setRequestHeader`、`[.]Close`、`[.]nodetypedvalue` 等 MSXML/ADODB 对象方法，但 ground_truth 的 `urls` 为空、`has_pwd_input:false`，明文 C2 地址与假密码输入框均未被静态证实。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标题与正文断言其为 GamaWiper『破坏性擦除』分支，但 ground_truth 的 head/tail 中仅见下载/拼接/ExecuteGlobal 加载机制，无任何擦除、覆盖写或破坏性文件操作字节，wiper 定性不可证实。
- 原 MD 的 coercion_mechanisms『ukrainian_official_document_lnk_or_archive_lure』在 VBS 字节中无对应诱饵文案、文档名或 LNK 字符串，实为父事件外推，非本样本实证。
- 原 MD 声称 SG 静态图谱可直接命中，但样本使用随机变量名 + 字符串分片 + Rnd/Loop 死代码，ground_truth 中无家族唯一常量，SG 可命中性被高估。
- ground_truth 提取结果 urls 为空、has_pwd_input=false，原 MD 所隐含的 C2 端点与二阶段投递路径均未获静态证实；capture 日期 2025-12-19、archive_sha256、原始名 loader.vbs 均来自仓库元数据而非样本字节。
<!-- CLAUDE_AUDIT_END -->
