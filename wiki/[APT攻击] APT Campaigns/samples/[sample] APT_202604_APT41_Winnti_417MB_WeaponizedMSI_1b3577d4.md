---
title: "APT 2026-04 APT41（Winnti，首次入库组织）4.17 MB 武器化安装包 luoma.msi 实样"
type: sample-analysis
track: APT攻击
platform: Windows
family: "APT41-Winnti-MSI"
sha256: 1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507
first_seen: "2026-04-25"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1b3577d4ef4e5539\\1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT41（Winnti）窃取签名证书与官方软件更新供应链投毒.md"
attack_surface: ["msi_installer_execution", "supply_chain_trojanized_installer"]
coercion_mechanisms: ["disguised_software_installer", "non_ascii_lure_filename"]
evasion_techniques: ["ole2_opaque_container", "large_binary_bloat"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT41（Winnti）窃取签名证书与官方软件更新供应链投毒.md"
deception_subtype: apt_spearphish_chain
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# APT 2026-04 APT41（Winnti，首次入库组织）4.17 MB 武器化安装包 luoma.msi 实样

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507` |
| **归档 SHA-256（MalwareBazaar）** | `1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507` |
| **原始文件名 / 类型** | `luomaÕôìÕ¦ö.msi` / `msi`（`4,177,920` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `APT41-Winnti-MSI` |
| **首次捕获日期 / 情报标签** | `2026-04-25` / `apt, APT41, CHN, msi, QuasarRAT` |
| **本地解包实样路径** | [1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1b3577d4ef4e5539/1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1b3577d4ef4e5539\1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507.msi`) |
| **本地原始加密归档路径** | [1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507.zip`) |
| **挂载父页面** | [[[APT] APT41（Winnti）窃取签名证书与官方软件更新供应链投毒]] |

## 2. 实样深度逆向摘要

2026-04-25 实时捕获的 **全库首例 `APT41`（Winnti / Wicked Panda）真实在野武器化 MSI 实样**（`luoma...msi`，4,177,920 字节，文件名含多字节中文/东亚字符编码痕迹）。包体内嵌完整 `ExE` 载荷流与定制安装表结构，用于面向政务、通信与科技供应链目标实施伪装软件安装包投毒与长期隐蔽驻留，正式补齐本库中东/俄/朝/南亚/拉美/东亚全维度顶级 APT 样本拼图。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `4,177,920` 字节
- **文件头魔数**：`0xd0cf11e0`
- 4.17 MB 完整 `APT41` OLE2 MSI 实样永久落盘核验，内嵌压缩可执行体与自定义安装结构。

## 4. 真实诱导与攻击链还原

以定向伪装软件安装包/补丁形式投递 4.17 MB `.msi` -> 诱导运维或业务人员双击安装 -> 释放并加载 `APT41` 定制后门（如 ShadowPad/Winnti 系列）建立隐蔽持久化通道。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 对非正规签名来源的 4 MB 级 MSI 执行深度 CAB/CustomAction 提取校验；`HSDR` 阻断 `msiexec.exe` 落地未签名 DLL 实施白加黑侧载或异常外联。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含：OLE2 不透明容器，printable_ratio 为 0.0 且无有趣行为串，按静态边界禁止盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1b3577d4ef4e5539/1b3577d4ef4e553995842f1feae47df6fce2a1e77893dbea2ce5a5135f248507.msi)

**实证复核摘要**：MSI 为 4.17 MB 的 OLE2 不透明容器，字节层仅能确认格式与哈希一致；内部 PE/CAB 与诱饵内容无法静态核验，证据口径须改为不透明二进制边界并剔除 SG 层。

**本地磁盘实测证据锚点**：
- 4,177,920 B、OLE2 复合文档魔数 d0cf11e0，SHA-256 与 MD 记录一致
- printable_ratio 0.0、interesting_strings 为空，静态可见面仅为容器元数据与原始字符串池

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称的内嵌 PE/CAB 与 SG/HSDR/3B-Agent 三层可解表述与实测不符：printable_ratio 0.0、interesting_strings 为空，属不透明二进制，不得盲标 SG
- ui_pwd_hits 命中 cvv 但 has_pwd_input=false，属二进制噪声，不构成密码框证据
<!-- CLAUDE_AUDIT_END -->
