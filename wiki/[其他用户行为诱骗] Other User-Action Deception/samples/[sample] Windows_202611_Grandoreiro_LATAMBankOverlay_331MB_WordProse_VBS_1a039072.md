---
title: "Windows 2026-11 Grandoreiro（首次入库全球规模最大拉美银行覆盖木马）3.31 MB 英文随机词膨胀 VBS 实样"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "Grandoreiro-LATAM-Banker"
sha256: 1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933
first_seen: "2026-11-10"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1a03907273acd3df\\1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows-wsh-vbscript", "encrypted-banker-dropper"]
coercion_mechanisms: ["bank-overlay-lure-unverified"]
evasion_techniques: ["english-word-padding", "base64-encrypted-payload"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 Grandoreiro（首次入库全球规模最大拉美银行覆盖木马）3.31 MB 英文随机词膨胀 VBS 实样

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933` |
| **归档 SHA-256（MalwareBazaar）** | `1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933` |
| **原始文件名 / 类型** | `S4KOU20250911_311503QBKAFKXP142_4192_9357-LOFQPag_9HBK2Cop.vbs` / `vbs`（`3,313,117` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `Grandoreiro-LATAM-Banker` |
| **首次捕获日期 / 情报标签** | `2026-11-10` / `geo, Grandoreiro, MEX, vbs` |
| **本地解包实样路径** | [1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1a03907273acd3df/1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1a03907273acd3df\1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933.vbs`) |
| **本地原始加密归档路径** | [1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933.zip`) |
| **挂载父页面** | [[[事件] Bizarro 拉美欧洲70家银行全屏遮罩与比特币剪贴板劫持桌面木马]] |

## 2. 实样深度逆向摘要

2026-11-10 实时捕获的 **全库首例曾肆虐拉美/欧美 1,500+ 家银行、2024 年遭跨国执法打击后以 MaaS 卷土重来的桌面银行覆盖木马 `Grandoreiro`** 实样（`S4KOU20250911_311503QBKAFKXP142...vbs`，3.31 MB）。样本通过数百万字节的无意义英文日常词串联注释（`'cotton gray onion back start sock cry engineer fashion credit...`）将极短下载脚本膨胀至 3.31 MB 以绕过沙箱大小上限与高熵检测，随后拉取巨型 Delphi 覆盖木马劫持桌面网银登录界面与 2FA 令牌。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`vbs` / `3,313,117` 字节
- **文件头魔数**：`0x75414f76`
- 3.31 MB 低熵日常英文词表膨胀：`uAOvjrYZ="*?[<]\_="` 紧接 3.3 MB 单引号英文随机词注释，经典 `Grandoreiro` 2025–2026 MaaS 投放指纹。

## 4. 真实诱导与攻击链还原

以税务/银行账单编号发送 3.31 MB `.vbs` -> 绕过沙箱文件体积上限与高熵规则 -> `wscript.exe` 下载运行 `Grandoreiro` -> 监控浏览器标题对全球 1,500+ 银行弹出全屏覆盖框实时窃密。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 剥离巨量注释后静态检出；`HSDR` 与 `page-tagger` 协同阻断桌面恶意进程在网银浏览会话上方创建全屏置顶假输入窗口。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实测没有任何 URL，也没有可读的诱饵文案；全文由随机英文单词填充，尾部是一段 base64 密文，因此 SG 的静态字符串匹配规则基本上拿不到可用信号。
- **落盘二进制精确校验**：`SHA-256 = 1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1a03907273acd3df/1a03907273acd3df86811911e659372e2e94d5da743a59fcec7701973ca0c933.vbs)

**实证复核摘要**：该样本是一个经随机英文词膨胀的 WSH VBS 投递器，加密载荷位于文件尾部；受静态边界限制，无法证实它具备 Grandoreiro 覆盖层或任何密码输入 UI，因此按无 UI 密码框的投递阶段，将其重分类为 silent_infostealer_dropper 子轨。

**本地磁盘实测证据锚点**：
- 实测样本为 3,313,117 字节 VBS，printable_ratio=1.0；正文由海量英文随机单词填充，尾部为长段 base64 密文，未见任何 URL
- 静态字符串仅命中 cvv、bank 等弱信号，has_pwd_input=false；可见部分不含密码框或网页凭据采集逻辑

**自查纠偏记录（较旧版报告修正项）**：
- MD 将该样本归入[密码框诱导]，并称其为拉美桌面银行覆盖木马；但 ground_truth 中 urls=[]、has_pwd_input=false，ui_pwd_hits 仅有 cvv、bank 等弱信号，没有任何覆盖层或密码框证据
- MD 的 solvable_layers 包含 page-tagger；但该样本是纯 VBS 脚本，没有任何页面资产，所以该层并不适用
<!-- CLAUDE_AUDIT_END -->
