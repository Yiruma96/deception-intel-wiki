---
title: "[sample] HTA_InvoicePDFXMLHTTP_6ecbb803（2026-12-04 1.6KB极简双扩展名invoice.pdf.hta无窗MSXML2.XMLHTTP拉取公网IP载荷）"
category: 高危权限诱导
platform: Windows
family: HTA-InvoiceXMLHTTP
sha256: 6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152
first_seen: 2026-12-04
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6ecbb803b0e6f6a2\\6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152.hta"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152.zip"
attack_surface: ["windows_hta_stager", "remote_payload_fetch"]
coercion_mechanisms: ["double_extension_invoice_lure"]
evasion_techniques: ["offscreen_zero_size_window", "randomized_delayed_execscript"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Windows/HTA, 高危权限诱导, HTA-InvoiceXMLHTTP]
created: 2026-12-07
updated: 2026-12-07
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] HTA_InvoicePDFXMLHTTP_6ecbb803（2026-12-04 1.6KB极简双扩展名invoice.pdf.hta无窗MSXML2.XMLHTTP拉取公网IP载荷）

> **一句话核心结论**：2026-12-04 捕获的 1,622 字节极简发票双扩展名 HTA（`invoice_mc3_976878e2cc.pdf.hta`），瞬间移出屏幕外并借 `ActiveXObject("MSXML2.XMLHTTP.6.0")` 从裸 IP `171[.]22[.]133[.]62/.../invoice_mc3_976878e2cc.txt` 拉取二阶段脚本无文件执行。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152` |
| 威胁家族 / 平台 / 日期 | **HTA-InvoiceXMLHTTP** / Windows/HTA / `2026-12-04` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马]] |
| 原始文件名 / 体积 | `invoice_mc3_976878e2cc.pdf.hta` / `1,622` 字节 |
| 静态结构与脚本特征 | `hta_app, win_script_exec` |
| 页面标题 | `` |
| 本地样本实体路径 | [6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152.hta](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6ecbb803b0e6f6a2/6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152.hta) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6ecbb803b0e6f6a2\6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152.hta`) |
| 本地加密归档包（密码 `infected`） | [6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **极薄双扩展名无文件加载器**：主文件不足 2 KB、零内嵌恶意二进制，纯靠 `.pdf.hta` 欺骗双击后经 `MSXML2.XMLHTTP.6.0` 从裸 IP 读取伪装 `.txt` 的远程二阶段载荷。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`windows_hta_double_extension_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`double_extension_invoice_pdf_hta_lure`
- **对抗规避手法（`evasion_techniques`）**：`compact_1_6kb_hta_stager`, `window_resize_0_moveto_minus_32000`, `msxml2_xmlhttp_remote_txt_stage`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — HTA 全文 1,622 字节、printable_ratio=1.0，内部无可见登录/密码 UI，窗口自移出屏幕，诱饵仅存在于文件名 invoice.pdf.hta，SG 无文本面可判。
- **落盘二进制精确校验**：`SHA-256 = 6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6ecbb803b0e6f6a2/6ecbb803b0e6f6a27eeaf678bca9f6f299a7caa4881dfc64dfd57683ee6a5152.hta)

**实证复核摘要**：1,622 字节全明文 HTA 经 invoice_*.pdf.hta 双扩展名诱导运行，隐藏窗口后从裸 IP 拉取文本阶段并以 execScript 执行，属可完整字节验证的 Windows 下载执行器；其欺骗点位于文件名而非页面 UI。

**本地磁盘实测证据锚点**：
- 全文可见 ActiveXObject("MSXML2.XMLHTTP.6.0") 回退 WinHttp.WinHttpRequest.5.1，向 hxxp://171[.]22[.]133[.]62/9ac3b99c.../doc/invoice_mc3_976878e2cc[.]txt 发起 GET
- 脚本先将窗口 resizeTo(0,0) 并 moveTo(-32000,-32000)，随后以 90–300 秒随机延时与 60 秒定时器调用 window.execScript 执行 VBScript 函数

**自查纠偏记录（较旧版报告修正项）**：
- MD 归类为高危权限诱导，但实测为 Windows HTA 远程拉取执行器，不涉及任何权限诱导 UI
- 二阶段 invoice_...txt 的“无文件执行”具体效果仅能由 execScript 调用与 GET 请求推断，ground_truth 未给出载荷内容
<!-- CLAUDE_AUDIT_END -->
