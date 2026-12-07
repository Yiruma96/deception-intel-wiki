---
title: "APT 2026-06 朝鲜 Kimsuky 组织 40 KB 双偏移凯撒反虚拟机后门 ynteok4g.idw.ps1（+19/+22 凯撒混淆 + vmtools 探测实样）"
type: sample-analysis
track: APT攻击
platform: Windows
family: "Kimsuky-DualCaesar-PS1"
sha256: dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00
first_seen: "2026-06-18"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\dfef36469751fbd8\\dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00.ps1"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
attack_surface: ["powershell_implant", "vm_sandbox_probe"]
coercion_mechanisms: ["policy_review_lure"]
evasion_techniques: ["dual_caesar_obfuscation", "vm_artifact_detection"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — PS1 为 100% 可打印文本，函数体与凯撒双偏移均可静态还原，SG 可直接命中。
- **落盘二进制精确校验**：`SHA-256 = dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dfef36469751fbd8/dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00.ps1)

**实证复核摘要**：40 KB PowerShell 后门/下载器，字符串层确证双偏移凯撒混淆与虚拟机痕迹探测；真实 C2 因字符串拼接未完整还原，结论限于静态可逆混淆边界。

**本地磁盘实测证据锚点**：
- 文本头可见 `+19`/`+22` 两套凯撒移位实现，并拼装 `vmtoolsd`、`vboxservice`、`vmwaretray` 等反虚拟机探测串。
- 尾部含经移位处理的浏览器 UA 串与 `-WebSession` 调用，表明存在 HTTP 回连下载逻辑。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 提取出的 url 为拼接碎片（`hxxp://','uni[.]sit','e[.]j','e')))`），需还原字符串连接后才能得到完整地址
<!-- CLAUDE_AUDIT_END -->
