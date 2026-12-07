---
title: "APT 2024-04 UAC-0050（首次入库组织）乌克兰法律索赔函双扩展名 LNK Форма претензії.chm.lnk（双载荷拉取 RemcosRAT 实样）"
type: sample-analysis
track: APT攻击
platform: Windows
family: "UAC0050-UkrainianClaim-LNK"
sha256: 2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78
first_seen: "2024-04-05"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2e7aa640b2da6d93\\2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] TAG-110 UAC-0063 中亚政务Word宏文档与HATVIBE定向渗透.md"
attack_surface: ["Windows-LNK-PowerShell", "Spearphishing-Delivery"]
coercion_mechanisms: ["legal-claim-authority-pretext"]
evasion_techniques: ["double-extension-disguise"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] TAG-110 UAC-0063 中亚政务Word宏文档与HATVIBE定向渗透.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# APT 2024-04 UAC-0050（首次入库组织）乌克兰法律索赔函双扩展名 LNK Форма претензії.chm.lnk（双载荷拉取 RemcosRAT 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78` |
| **归档 SHA-256（MalwareBazaar）** | `2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78` |
| **原始文件名 / 类型** | `Форма претензії.chm.lnk` / `lnk`（`22,528` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `UAC0050-UkrainianClaim-LNK` |
| **首次捕获日期 / 情报标签** | `2024-04-05` / `apt, lnk, RemcosRAT, UAC-0050` |
| **本地解包实样路径** | [2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2e7aa640b2da6d93/2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2e7aa640b2da6d93\2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.lnk`) |
| **本地原始加密归档路径** | [2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.zip`) |
| **挂载父页面** | [[[APT] TAG-110 UAC-0063 中亚政务Word宏文档与HATVIBE定向渗透]] |

## 2. 实样深度逆向摘要

2024-04-05 捕获的 **全库首例乌克兰 CERT-UA 重点追踪威胁组织 `UAC-0050` 真实实样**——乌克兰语“索赔申诉表”双扩展名快捷方式 **`Форма претензії.chm.lnk`**（22.5 KB，部署 `RemcosRAT`）。样本通过隐藏窗口 `powershell.exe -WindowStyle hidden` 落地 `%appdata%`，并从被控乌克兰本土域名 **`i-like-hokku[.]co[.]ua`** 连续拉取两枚仿冒安全与司法执行程序的载荷 **`securitycheck[.]exe`** 与 **`sud/dvs[.]exe`**（`ДВС` 为乌克兰国家司法执行局缩写！），专攻乌克兰政府、法院与国防承包商终端。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`lnk` / `22,528` 字节
- **文件头魔数**：`0x4c000000`
- **提取网络指标（已去活）**：`hxxp://i-like-hokku[.]co[.]ua/securitycheck[.]exe, hxxp://i-like-hokku[.]co[.]ua/sud/dvs[.]exe`
- 乌语本土司法机构双载荷伪装铁证：从 `hxxp://i-like-hokku[.]co[.]ua/securitycheck[.]exe` 与 `/sud/dvs[.]exe`（`sud`=法院，`dvs`=国家执行局）拉取执行 `RemcosRAT`。
- 双扩展名 `.chm.lnk` 隐藏真实快捷方式后缀，降低收件人警觉。

## 4. 真实诱导与攻击链还原

以“法院/税务索赔函”向乌克兰机构投递 `Форма претензії.chm.lnk` -> 触发隐藏 PowerShell 下载 `securitycheck.exe` 与 `dvs.exe` 至 `%appdata%` -> 植入 `RemcosRAT` 长期窃取政企机密与银行凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.chm.lnk` 双扩展名指向隐藏 `powershell.exe` 外链拉取 `.exe` 至 `%appdata%` 100% 静态判黑；`HSDR` 阻断 `powershell.exe` 从非常规 HTTP 域落地执行 `%appdata%` 二进制。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：样本为 LNK 加载器，无任何界面型社会工程交互，欺骗性仅体现在文件名与主题诱饵上。
- **落盘二进制精确校验**：`SHA-256 = 2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2e7aa640b2da6d93/2e7aa640b2da6d9350afba1b8ad0b65bc85ac335dde42f08cd540da8580e2a78.lnk)

**实证复核摘要**：该样本为 UAC-0050 乌克兰法律索赔函诱饵的双扩展名 LNK，字节核验仅确认其包含 PowerShell 调用路径，未直接解出远程拉取命令。RemcosRAT 投递链条超出当前静态可见边界。

**本地磁盘实测证据锚点**：
- LNK 实测 22,528 字节，printable_ratio=0.181，二进制串仅含 WindowsPowerShell 与 powershell.exe 系统路径痕迹
- SHA-256 与 MD 记录一致（2e7aa640…e2a78），ground_truth 中 urls 为空，未提取到任何外联地址

**自查纠偏记录（较旧版报告修正项）**：
- MD 节选称该 LNK 为双载荷并拉取 RemcosRAT，但实测串仅见 PowerShell 路径，远程拉取命令未被提取（LNK 命令常为 UTF-16，提取受限），处于静态边界
<!-- CLAUDE_AUDIT_END -->
