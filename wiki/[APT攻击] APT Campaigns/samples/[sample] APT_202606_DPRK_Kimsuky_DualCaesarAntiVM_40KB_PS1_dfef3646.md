---
title: "APT 2026-06 朝鲜 Kimsuky 组织 40 KB 双偏移凯撒反虚拟机后门 ynteok4g.idw.ps1（+19/+22 凯撒混淆 + vmtools 探测实样）"
type: sample-analysis
track: "APT攻击"
platform: "Windows"
family: "Kimsuky-DualCaesar-PS1"
sha256: "dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00"
first_seen: "2026-06-18"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dfef36469751fbd8\dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00.ps1"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00.zip"
parent_page: "[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
attack_surface: ["Windows-PowerShell-APT-Implant", "Targeted-ThinkTank-Espionage"]
coercion_mechanisms: ["academic-or-policy-lure-post-click-stage"]
evasion_techniques: ["dual-shift-caesar-cipher-19-22-string-obfuscation", "vmtools-vmsrv-sandbox-detection", "logs-directory-exfil-staging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# APT 2026-06 朝鲜 Kimsuky 组织 40 KB 双偏移凯撒反虚拟机后门 ynteok4g.idw.ps1（+19/+22 凯撒混淆 + vmtools 探测实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00` |
| **归档 SHA-256（MalwareBazaar）** | `dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00` |
| **原始文件名 / 类型** | `ynteok4g.idw.ps1` / `ps1`（`40,134` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `Kimsuky-DualCaesar-PS1` |
| **首次捕获日期 / 情报标签** | `2026-06-18` / `Kimsuky, ps1` |
| **本地解包实样路径** | [dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/dfef36469751fbd8/dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dfef36469751fbd8\dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00.ps1`) |
| **本地原始加密归档路径** | [dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00.zip`) |
| **挂载父页面** | [[[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗]] |

## 2. 实样深度逆向摘要

2026-06-18 实时捕获的朝鲜 **`Kimsuky`** 40.1 KB PowerShell 侦察与信息窃取后门 **`ynteok4g.idw.ps1`**。样本沿袭并升级了 `Kimsuky` 标志性的 **动态多偏移凯撒加密**（同一数组内混用 `+19` 与 `+22` 两种移位解码：`cteula` 移 `+19` 得 `vmware`、`zqywvzg` 移 `+22` 得 `vmupsvc` 风格探测词，并夹杂碎片拼接 `'v','m','s','rv','c'` 与 `'vmt'+'ool'+'s'` 检测 VMware 沙箱！），通过环境核验后即执行 `p-s` 将收集数据上传至远端 `logs/` 目录。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`ps1` / `40,134` 字节
- **文件头魔数**：`0x66756e63`
- 双偏移凯撒解码实证：`ToCharArray()|%{$c=[int]$_;...($c-97+19)%26}` 与 `+22` 并用，直接解密还原反虚拟机探测列表并衔接 `logs/` 外传逻辑。

## 4. 真实诱导与攻击链还原

由 `Kimsuky` CHM/LNK/HWP 鱼叉附件触发落地 `ynteok4g.idw.ps1` -> 经双偏移凯撒解密执行 VMware 沙箱探测 -> 在真实目标学者/政企终端持续收集文档、按键与浏览器凭据上传 `logs/`。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 PowerShell 内高频出现 `($c-97+N)%26` 内联凯撒解码 + `vmtools` 字符串碎片静态判黑；`HSDR` 阻断 PowerShell 异常采集敏感文档并外传未知 C2。
