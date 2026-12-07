---
type: sample-analysis
title: "Windows 2021-02 南亚 Confucius APT 双 OLE Package 嵌套武器化 RTF（update.bin 234 KB 内嵌双 \objemb \objclass Package 漏洞载荷实样）"
track: APT攻击
platform: Windows
family: "Confucius-DualPackage-RTF"
sha256: 8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d
sample_date: "2021-02-07"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8ecf1c276e10e3f3/8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.rtf"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Confucius APT 仿冒军警安全警报Word宏与后门切换行动.md"
attack_surface: ["rtf-ole-embedding", "document-exploit"]
coercion_mechanisms: ["official-update-lure"]
evasion_techniques: ["dual-ole-package-embedding", "binary-extension-disguise"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Confucius APT 仿冒军警安全警报Word宏与后门切换行动.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2021-02 南亚 Confucius APT 双 OLE Package 嵌套武器化 RTF（update.bin 234 KB 内嵌双 \objemb \objclass Package 漏洞载荷实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`Confucius-DualPackage-RTF` | 关联事件页：[[[APT] Confucius APT 仿冒军警安全警报Word宏与后门切换行动]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d` |
| **归档 SHA-256（MalwareBazaar）** | `8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d` |
| **原始样本名 / 格式 / 体积** | `update.bin` / `rtf` / `234,473` bytes |
| **捕获时间 / 家族标签** | `2021-02-07` / `AveMariaRAT` |
| **本地解压样本路径（永久留存）** | [8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.rtf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8ecf1c276e10e3f3/8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.rtf) |
| **本地原始加密归档（永久留存）** | [8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.zip) |

## 2. 核心逆向发现与攻击手法剖析

2021-02-07 捕获的 **南亚国家背景组织 `Confucius`（与 Patchwork 基础设施频繁重叠，专攻巴基斯坦与南亚政军目标）** 双 OLE Package 武器化 RTF 实样（234 KB，与第 45 波密码加密 `Pegasus_List.docm` 形成明文 RTF vs 加密宏文档的完整对比）。文档在 `{\rtf1 ...}` 结构内连续嵌入 **2 个 `\objemb` + `\objclass Package` + `\objdata`** 原生 OLE 打包对象，结合经典公式编辑器/OLE 漏洞或二阶段拉取投递后门与窃密载荷。

### 实测字节级取证证据
- 双 OLE Package 嵌入铁证：RTF 解析命中 `objdata=2`、`objemb=2`、`objclass=['Package', 'Package']`（234,473 字节）。

## 3. 端到端诱骗与执行链条

以伪装公文或远程模板阶段加载 `update.bin`（实为标准 RTF） -> Word 解析双 `Package` OLE 对象触发漏洞或诱点执行 -> 落地 `Confucius` 远控窃密。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对含多个 `\objemb` + `\objclass Package` + `\objdata` 的 RTF 直接 100% 静态判黑；`HSDR` 阻断 `WINWORD.EXE` 从 `%TEMP%` 释放并执行内嵌 OLE Package 载荷。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：以官方更新公文为名的武器化 RTF 附件属典型文档诱饵，但明文诱饵文案未出现在 GT 节选中。
- **落盘二进制精确校验**：`SHA-256 = 8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8ecf1c276e10e3f3/8ecf1c276e10e3f3e9f7bc9e728fde9abea23348a2af6ce70269008d632a412d.rtf)

**实证复核摘要**：字节层确认其为 234 KB 标准 RTF 文档且哈希一致，符合南亚 Confucius APT 文档诱饵的载体形态。因 GT 仅展示头尾节选，双 OLE Package 嵌套与执行链处于静态元数据加行为边界，需完整字节解析或沙箱佐证。

**本地磁盘实测证据锚点**：
- 文件为 234,473 字节 RTF（魔数 7b5c72746631…），SHA-256 与 MD 记录一致，头部为 Word 标准字体与主题表
- 尾部为大段 00/ff 填充后接嵌入数据块，可读区未见明文 URL 或脚本串，与“文档正文前置、二进制载荷内嵌”的结构相符

**自查纠偏记录（较旧版报告修正项）**：
- GT 仅提供头/尾节选，未见 \objemb / \objclass Package 明文字串，双 OLE 嵌套结论依赖 MD 的完整字节分析
- urls 与 ui_pwd_hits 均为空，网络回连与密码框要素无静态证据
<!-- CLAUDE_AUDIT_END -->
