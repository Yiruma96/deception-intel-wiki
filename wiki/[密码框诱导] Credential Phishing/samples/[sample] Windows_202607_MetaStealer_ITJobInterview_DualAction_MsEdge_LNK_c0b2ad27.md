---
title: "Windows 2026-07 MetaStealer IT 面试指南双动作 LNK（前台 msedge 弹真指南 PDF + 后台同步窃密实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "MetaStealer-JobLure-LNK"
sha256: "c0b2ad27cbc88b9f9879923572ef88eefc509d69170fba16589ff382da463933"
first_seen: "2026-07-15"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c0b2ad27cbc88b9f\c0b2ad27cbc88b9f9879923572ef88eefc509d69170fba16589ff382da463933.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c0b2ad27cbc88b9f9879923572ef88eefc509d69170fba16589ff382da463933.zip"
parent_page: "[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案.md"
attack_surface: ["Windows-LNK-Command-Execution", "Windows-Dual-Decoy-Credential-Theft"]
coercion_mechanisms: ["it-job-interview-preparation-guide-lure", "foreground-msedge-decoy-pdf-distraction"]
evasion_techniques: ["lnk-relative-path-cmd-masquerade", "dual-action-decoy-and-payload-same-host"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-07 MetaStealer IT 面试指南双动作 LNK（前台 msedge 弹真指南 PDF + 后台同步窃密实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c0b2ad27cbc88b9f9879923572ef88eefc509d69170fba16589ff382da463933` |
| **归档 SHA-256（MalwareBazaar）** | `c0b2ad27cbc88b9f9879923572ef88eefc509d69170fba16589ff382da463933` |
| **原始文件名 / 类型** | `IT-Job-Interview-Preparation-Guide.pdf.lnk` / `lnk`（`2,092` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `MetaStealer-JobLure-LNK` |
| **首次捕获日期 / 情报标签** | `2026-07-15` / `lnk, metastealer` |
| **本地解包实样路径** | [c0b2ad27cbc88b9f9879923572ef88eefc509d69170fba16589ff382da463933.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c0b2ad27cbc88b9f/c0b2ad27cbc88b9f9879923572ef88eefc509d69170fba16589ff382da463933.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c0b2ad27cbc88b9f\c0b2ad27cbc88b9f9879923572ef88eefc509d69170fba16589ff382da463933.lnk`) |
| **本地原始加密归档路径** | [c0b2ad27cbc88b9f9879923572ef88eefc509d69170fba16589ff382da463933.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c0b2ad27cbc88b9f9879923572ef88eefc509d69170fba16589ff382da463933.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c0b2ad27cbc88b9f9879923572ef88eefc509d69170fba16589ff382da463933.zip`) |
| **挂载父页面** | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实样深度逆向摘要

2026-07-15 实时捕获的面向开发者与 IT 求职者的定向社工实样 `IT-Job-Interview-Preparation-Guide.lnk`（`MetaStealer`）。样本通过相对路径 `..\..\..\WINDOWS\system32\cmd.exe` 启动双动作命令链：前台第一时间调用系统自带 **`msedge "hxxps://slot-send[.]pro/IT-Job-Interview-Preparation-Guide[.]pdf"`** 为求职者展示逼真的 IT 面试备考 PDF 消除怀疑，后台则同步从同一站点 **`hxxps://slot-send[.]pro/file/se...`** 下载运行 `MetaStealer`，针对性收割开发者本机浏览器 Cookie、SSH/云端凭据与加密钱包。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`lnk` / `2,092` 字节
- **提取网络指标（已去活）**：`hxxps://slot-send[.]pro/IT-Job-Interview-Preparation-Guide[.]pdf, hxxps://slot-send[.]pro/file/se`
- 同站双轨诱饵/载荷铁证：LNK 内 UTF-16LE 参数实测包含 `start msedge "hxxps://slot-send[.]pro/IT-Job-Interview-Preparation-Guide[.]pdf"` 及后台载荷地址 `hxxps://slot-send[.]pro/file/se...`。
- 精准瞄准高价值 IT 求职人群：复用与朝鲜 Lazarus 类似的招聘面试社工剧本，但背后为商业 MaaS 窃密木马 `MetaStealer`。

## 4. 真实诱导与攻击链还原

冒充招聘顾问发送“IT 面试备考指南”压缩包 -> 求职者双击内部 `.lnk` -> 前台 Edge 浏览器立刻打开真实 PDF 指南麻痹受害者 -> 后台无声拉取执行 `MetaStealer` 盗取全部浏览器保存密码与开发凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.lnk` 指向 `cmd.exe /c` 且在同一命令行同时启动浏览器打开远程 PDF 与后台下载器直接静态判黑；`HSDR` 在 `cmd.exe` 同步触发浏览器展示与临时目录载荷执行时实时拦截。
