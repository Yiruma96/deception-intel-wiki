---
title: "Windows 2026-11 NetSupport / SnappyClient 伪装 EdgeSecure 极简 10KB MSI（冒充 GitHub Desktop 投放商业 RMM 实样）"
type: sample_analysis
track: 高危权限诱导
platform: Windows
family: "NetSupport (SnappyClient)"
sha256: 90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7
first_seen: "2026-11-05"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\90bba4c2d5e07c42\\90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7.zip"
attack_surface: ["tiny-msi-downloader", "service-install-persistence"]
coercion_mechanisms: ["fake-installer-branding"]
evasion_techniques: ["tiny-10kb-container", "cab-payload-concealment"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
deception_subtype: commercial_rmm_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-11 NetSupport / SnappyClient 伪装 EdgeSecure 极简 10KB MSI（冒充 GitHub Desktop 投放商业 RMM 实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7` |
| **原始交付文件名 / 归档** | `helm3301.msi` |
| **归属家族 / 赛道** | `NetSupport (SnappyClient)` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-11-05`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `10,752` 字节 |
| **本地落盘路径（永久留存）** | [90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/90bba4c2d5e07c42/90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7.msi) |
| **本地归档路径** | [90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7.zip) |
| **父级事件档案** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 核心发现摘要

2026-11-05 捕获的 **`NetSupport`（SnappyClient）** 商业远控滥用极简安装器 `helm3301.msi`（仅 **10 KB**，MalwareBazaar 关联诱饵标签 `github-desktop-ug`）——本库实证落盘的**第 5 类被黑产大规模滥用的商业 RMM/远控工具**。该 10 KB MSI 将自身产品名伪装为 `EdgeSecure 1.0`（`ProductCode={E086DFBD-A953-4289-AB93-C5DB481968BC}`），借 `wscript` 自定义动作直接从 `hxxps://ohwcadvisor[.]com/takefiles/US/AutoAppSetup[.]exe` 拉取并静默部署完整 `NetSupport` 远控代理。

## 3. 逆向与静态结构实证

- 极限微型 MSI 壳：仅 10 KB OLE2 MSI 却通过 `wscript` 调用直连 `hxxps://ohwcadvisor[.]com/takefiles/US/AutoAppSetup[.]exe`（内嵌 `F1note.txt` 占位构件），规避直接投递 `.exe` 触发的浏览器与邮件阻断。
- 双重开发者/安全品牌伪装：分发页借 `github-desktop-ug` 冒充 GitHub Desktop 开发者客户端，MSI 属性则伪造 `EdgeSecure` 安全组件名称降低 UAC 安装心理防线。
- 商业 RMM 矩阵补全：连同 Wave 33 `AnyDesk`、Wave 36 `ConnectWise ScreenConnect` + `AteraAgent`、Wave 38 `SimpleHelp` 与本例 `NetSupport`，实证五类合法商业远控在 2025–2026 均被武器化为高危权限接管入口。

## 4. 完整诱导与攻击链还原

诱导开发者从伪 GitHub Desktop 站点下载 10 KB `helm3301.msi` -> 双击由 `msiexec.exe` 触发 `wscript` 拉取 `AutoAppSetup[.]exe` -> 静默落地 `NetSupport` 商业远控连接 C2（`23[.]94[.]252[.]99` / `31[.]56[.]53[.]146`）全面控制桌面与凭据。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-MSI-WScript-Dropper`, `Windows-Commercial-RMM-Abuse`
- **诱导心理机制**：`fake-github-desktop-installer-lure`, `fake-edgesecure-product-branding`
- **对抗逃逸特征**：`tiny-10kb-msi-downloader`, `wscript-remote-exe-fetch`, `commercial-netsupport-rmm-payload`
- **分层落地判定**：`SG` 针对 `<50 KB` 极简无商业签名 MSI 却包含 `wscript` + 外网 `.exe` URL 设立秒级阻断规则；`HSDR` 在 `msiexec.exe` 派生 `wscript` 下载可执行体并落地 `client32.exe`（NetSupport）时强拦截；`page-tagger` 与 `3B-Agent` 联动识别假 GitHub Desktop 分发页。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`commercial_rmm_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 10KB MSI 无可读 UI 文本，SG 不适用
- **落盘二进制精确校验**：`SHA-256 = 90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/90bba4c2d5e07c42/90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7.msi)

**实证复核摘要**：10KB MSI 在容器层确认服务安装表与内嵌 cab，属典型微型投递器；NetSupport RMM 载荷与 GitHub Desktop 伪装在 ground_truth 中无字节证据，需重写证据并下调 SG 可解层。

**本地磁盘实测证据锚点**：
- OLE/MSI 仅 10,752 字节、printable_ratio=0.875，表结构含 ServiceInstall/ServiceControl/Password/Arguments 与 cab1[.]cab，符合微型投递器形态
- sha256_actual=90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7 与 MD 一致

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 无 NetSupport、EdgeSecure、GitHub Desktop 或 wscript 明文，RMM 载荷与品牌诱饵仅见于 MD 标题
- MD 标注 SG 与 10KB 无 UI 文本容器不符
<!-- CLAUDE_AUDIT_END -->
