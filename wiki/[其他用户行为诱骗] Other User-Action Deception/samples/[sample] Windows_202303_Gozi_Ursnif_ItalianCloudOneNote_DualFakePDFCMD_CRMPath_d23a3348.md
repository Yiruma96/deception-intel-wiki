---
type: sample-analysis
title: "Windows 2023-03 欧洲银行木马 Gozi/Ursnif 意大利语云附件 OneNote（内嵌双伪 PDF 批处理 VM_9510.pdf.cmd / BR_2963.pdf.cmd + 暴露攻击者 Z:\CRM 路径实样）"
track: 其他用户行为诱骗
platform: Windows
family: "Gozi-ItalianCloud-OneNote"
sha256: d23a3348b7e5102bc1ef38c5de2236444a7479ca33ab1023334f1e924e8520c8
sample_date: "2023-03-31"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d23a3348b7e5102b/d23a3348b7e5102bc1ef38c5de2236444a7479ca33ab1023334f1e924e8520c8.one"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d23a3348b7e5102bc1ef38c5de2236444a7479ca33ab1023334f1e924e8520c8.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["onenote_embedded_container", "european_banking_trojan"]
coercion_mechanisms: ["cloud_attachment_double_click_lure"]
evasion_techniques: ["opaque_onenote_container", "embedded_attachment_opacity"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2023-03 欧洲银行木马 Gozi/Ursnif 意大利语云附件 OneNote（内嵌双伪 PDF 批处理 VM_9510.pdf.cmd / BR_2963.pdf.cmd + 暴露攻击者 Z:\CRM 路径实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`Gozi-ItalianCloud-OneNote` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `d23a3348b7e5102bc1ef38c5de2236444a7479ca33ab1023334f1e924e8520c8` |
| **归档 SHA-256（MalwareBazaar）** | `d23a3348b7e5102bc1ef38c5de2236444a7479ca33ab1023334f1e924e8520c8` |
| **原始样本名 / 格式 / 体积** | `redacted,file31.03.one` / `one` / `368,584` bytes |
| **捕获时间 / 家族标签** | `2023-03-31` / `Gozi` |
| **本地解压样本路径（永久留存）** | [d23a3348b7e5102bc1ef38c5de2236444a7479ca33ab1023334f1e924e8520c8.one](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d23a3348b7e5102b/d23a3348b7e5102bc1ef38c5de2236444a7479ca33ab1023334f1e924e8520c8.one) |
| **本地原始加密归档（永久留存）** | [d23a3348b7e5102bc1ef38c5de2236444a7479ca33ab1023334f1e924e8520c8.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d23a3348b7e5102bc1ef38c5de2236444a7479ca33ab1023334f1e924e8520c8.zip) |

## 2. 核心逆向发现与攻击手法剖析

补齐欧洲网银注入木马 **`Gozi / Ursnif（ISFB）`** OneNote 投递载体的意大利语实样 **`redacted,file31.03.one`**（368 KB）。页面以意大利语提示 **`Questo documento contiene allegati dal cloud`**（“此文档包含来自云端的附件”）诱导双击查看，内部暗藏双份伪 PDF 批处理 **`VM_9510.pdf.cmd`** 与 **`BR_2963.pdf.cmd`**，更罕见地保留了黑产 CRM 自动化投放工作台的原始本地构建路径 **`Z:\CRM\Prospects\2023-03\pdf\pr_03ZUOQ86.cmd`** 与 `pr_29GCOG44.cmd`，为溯源欧洲银行木马的客户线索（Prospects）工业化群发提供直接物证。

### 实测字节级取证证据
- 意大利语诱语 + 双 `.pdf.cmd` + CRM 原始路径铁证：`Questo documento contiene allegati dal cloud,`、`VM_9510[.]pdf[.]cmd`、`BR_2963[.]pdf[.]cmd`、`Z:\CRM\Prospects\2023-03\pdf\pr_03ZUOQ86[.]cmd`。

## 3. 端到端诱骗与执行链条

以意大利语“云端附件” OneNote 绕过宏封禁 -> 双击伪装 `.pdf.cmd` 触发 `cmd.exe` 拉取 `Gozi/Ursnif` DLL -> 注入浏览器实施欧洲网银 WebInject 窃取登录凭据与转账会话。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.one` 内嵌 `.pdf.cmd`/`.bat` 双扩展名脚本 100% 静态判黑；`HSDR` 阻断 `ONENOTE.EXE` 派生 `cmd.exe` 并监控浏览器进程遭未知 DLL 注入。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：不透明 OLE 复合容器，可打印率 2.5% 且无明文行为串，静态门控无法可靠成判。
- **落盘二进制精确校验**：`SHA-256 = d23a3348b7e5102bc1ef38c5de2236444a7479ca33ab1023334f1e924e8520c8` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d23a3348b7e5102b/d23a3348b7e5102bc1ef38c5de2236444a7479ca33ab1023334f1e924e8520c8.one)

**实证复核摘要**：368 KB OneNote 复合二进制，可打印率 2.5% 且无可读行为串，内嵌载荷与家族归因均无法在静态边界内证实；按不透明容器处理，并因无 UI 密码框将归类改为投递器子轨。

**本地磁盘实测证据锚点**：
- 文件为 368,584 字节 .one 复合容器，printable_ratio=0.025、binary_string_count=1624，interesting_strings 仅 1 条无意义拼接串
- sha256 与 MD 一致（d23a3348…），但家族 Gozi/Ursnif 与双伪 PDF 附件指控均依赖外部情报，超出静态可验证边界

**自查纠偏记录（较旧版报告修正项）**：
- printable_ratio=0.025 且仅 1 条无意义字符串，MD 所述内嵌 VM_9510.pdf.cmd / BR_2963.pdf.cmd 与 `Z:\CRM` 路径无法由实测字段证实
- ui_pwd_hits 仅弱命中 cvv 且 has_pwd_input=false，无 UI 密码框证据
<!-- CLAUDE_AUDIT_END -->
