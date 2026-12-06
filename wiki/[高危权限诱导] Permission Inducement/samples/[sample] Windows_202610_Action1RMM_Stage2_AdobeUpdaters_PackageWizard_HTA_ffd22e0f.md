---
title: "Windows 2026-10 Action1RMM 二阶段实样 adobe_updaters.hta（精准衔接第 41 波 Vercel 交易回执 PDF 的 Package Wizard 最小化 HTA）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "Action1RMM-Stage2-HTA"
sha256: "ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559"
first_seen: "2026-10-19"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ffd22e0f9d49e330\ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559.hta"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-MSHTA-HTML-Application", "Windows-Commercial-RMM-Abuse"]
coercion_mechanisms: ["fake-adobe-updater-package-wizard-pretext"]
evasion_techniques: ["vercel-app-white-domain-two-stage-chain", "hta-windowstate-minimize-stealth", "self-cmdline-path-regex-extraction"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-10 Action1RMM 二阶段实样 adobe_updaters.hta（精准衔接第 41 波 Vercel 交易回执 PDF 的 Package Wizard 最小化 HTA）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559` |
| **归档 SHA-256（MalwareBazaar）** | `ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559` |
| **原始文件名 / 类型** | `adobe_updaters.hta` / `hta`（`3,588` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `Action1RMM-Stage2-HTA` |
| **首次捕获日期 / 情报标签** | `2026-10-19` / `Action1RMM, hta, RMM_Action1` |
| **本地解包实样路径** | [ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559.hta](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ffd22e0f9d49e330/ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559.hta) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ffd22e0f9d49e330\ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559.hta`) |
| **本地原始加密归档路径** | [ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ffd22e0f9d49e33005c76a1f0dd8583ee048b5f0a668707684b6431612ea5559.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-10-19 实时捕获的 3,588 字节 **`Action1RMM` 二阶段实样 `adobe_updaters.hta`**，其内嵌回连域名 **`hxxps://user-iota-lake[.]vercel[.]app/`** 与第 41 波 `Action1RMM` 一阶段钓鱼 PDF `Transaction_receipt.pdf`（`99667236`，跳转 `user-iota-lake[.]vercel[.]app/adobe_updaters[.]zip`）**构成 100% 同基础设施两阶段完整物证闭环**！该 HTA 伪装为 `APPLICATIONNAME="Package Wizard"` 且启动即最小化（`WINDOWSTATE="minimize"`），在 `window.onload = bootSetup` 阶段拉取并静默部署合法商业远控 `Action1 RMM`。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`hta` / `3,588` 字节
- **文件头魔数**：`0x3c68746d`
- **提取网络指标（已去活）**：`hxxps://user-iota-lake[.]vercel[.]app/, hxxps://user-iota-lake[.]vercel[.]app/payment`
- 完整两阶段闭环实证：第 41 波 `Transaction_receipt.pdf`（`99667236`）-> Vercel 白域 `user-iota-lake[.]vercel[.]app/adobe_updaters[.]zip` -> 解压得到本波 `adobe_updaters.hta`（`ffd22e0f`）-> 静默安装 `Action1RMM`。
- 界面伪装配置：`APPLICATIONNAME="Package Wizard"`、`WINDOWSTATE="minimize"`、`MAXIMIZEBUTTON="no"`。

## 4. 真实诱导与攻击链还原

一阶段交易回执 PDF 诱点 Vercel 链接下载 `adobe_updaters.zip` -> 诱导双击内部 `adobe_updaters.hta` -> 最小化窗口静默执行 `bootSetup()` -> 部署 `Action1RMM` 代理纳管终端。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.hta` 含 `WINDOWSTATE="minimize"` + `vercel[.]app` + RMM 部署脚本静态定黑；`HSDR` 阻断 `mshta.exe` 下载安装第三方 RMM 客户端。
