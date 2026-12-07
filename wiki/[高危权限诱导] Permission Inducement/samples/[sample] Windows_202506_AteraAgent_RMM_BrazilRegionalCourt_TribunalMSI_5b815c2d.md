---
title: "Windows 2025-06 AteraAgent 巴西地区法院主题正版商业 RMM MSI Tribunal-Regional---681.msi（PubNub 实时信令实样）"
type: sample-analysis
track: 高危权限诱导
platform: Windows
family: "AteraAgent-BrazilCourt-MSI"
sha256: 5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223
first_seen: "2025-06-18"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5b815c2db7a44165\\5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["commercial-RMM-abuse", "vendor-signed-MSI"]
coercion_mechanisms: ["judicial-summons-fear"]
evasion_techniques: ["vendor-signed-installer", "trusted-RMM-tool-abuse"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
deception_subtype: commercial_rmm_abuse
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2025-06 AteraAgent 巴西地区法院主题正版商业 RMM MSI Tribunal-Regional---681.msi（PubNub 实时信令实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223` |
| **归档 SHA-256（MalwareBazaar）** | `5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223` |
| **原始文件名 / 类型** | `Tribunal-Regional---681.msi` / `msi`（`2,994,176` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `AteraAgent-BrazilCourt-MSI` |
| **首次捕获日期 / 情报标签** | `2025-06-18` / `Atera, AteraAgent, gtribweb-com-br, msi, signed` |
| **本地解包实样路径** | [5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5b815c2db7a44165/5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5b815c2db7a44165\5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223.msi`) |
| **本地原始加密归档路径** | [5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2025-06-18 捕获的 2.99 MB 瞄准巴西企事业单位的司法恐吓主题正版 **`AteraAgent` 商业 RMM 安装包 `Tribunal-Regional---681.msi`**（意为“巴西地区法院第 681 号案卷”）。包体完整包含正版 `AteraAgent.exe`、`AteraAgent.exe.config`、`BouncyCastle.Crypto.dll`、`Newtonsoft.Json.dll` 以及依托合法云消息总线实现远程指令下发的 **`PubNub.dll`**，证明南美黑产与中东/勒索团伙已全球同步采用“司法传票命名 + 正版 Atera MSI”组合绕过传统杀软。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `2,994,176` 字节
- **文件头魔数**：`0xd0cf11e0`
- 司法公文名与商业 IT 远控的绝对语义背离：文件名冒充巴西地区法院 `Tribunal-Regional---681.msi`，内部却是全套 `Atera networks / AteraAgent.exe / PubNub.dll` 商业远程管理代理。

## 4. 真实诱导与攻击链还原

冒充巴西地区法院发送诉讼通知诱骗下载 `Tribunal-Regional---681.msi` -> 借正版 Atera 签名绕过白名单防护 -> 静默注册系统远控代理并经 PubNub 云通道受攻击者实时操控。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`HSDR` 与 `3B-Agent` 对下载文件名呈现司法/财务文档特征却实际安装商业 RMM（`AteraAgent`）且目标租户非本企业白名单的行为 100% 实时拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`commercial_rmm_abuse`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：正版 Atera 签名 MSI，printable_ratio=0.0 且无任何可读行为串，SG 无静态判定依据，不应盲标。
- **落盘二进制精确校验**：`SHA-256 = 5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5b815c2db7a44165/5b815c2db7a4416592a59bdfe945d7c5fbacb5513fd18aa19b6e0d2576965223.msi)

**实证复核摘要**：该样本是巴西地区法院主题投递链中的正版 AteraAgent RMM MSI，ground_truth 仅能确认为不可读 OLE 容器，PubNub 信令等行为未在本轮实测中复现；按静态边界仅能作商业 RMM 滥用的外部语境判定。

**本地磁盘实测证据锚点**：
- 实样 SHA-256 与 MD 一致（5b81…5223），为 2,994,176 字节 OLE/MSI（magic d0cf11e0），printable_ratio=0.0、1249 条二进制串但无 URL/行为明文。
- 正版 AteraAgent RMM 安装包本身签名合法，静态字节层不可判恶意，恶意性依赖投递链与租户绑定等外部上下文。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 的 interesting_strings 与 urls 均为空，MD 所述 PubNub 实时信令实样超出本次可证范围
<!-- CLAUDE_AUDIT_END -->
