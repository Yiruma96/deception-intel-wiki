---
title: "[sample] HTA_TurkishRFQPolyglot_ce28f64b（2026-12-04 土耳其B2B询价单HTA-Batch多态文件+窗口移出屏幕-32000像素+charCode动态eval）"
category: 高危权限诱导
platform: Windows
family: HTA-OffscreenPolyglot
sha256: ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991
first_seen: 2026-12-04
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ce28f64ba424d653\\ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991.hta"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991.zip"
attack_surface: ["windows_hta", "offscreen_hidden_execution"]
coercion_mechanisms: ["no_infile_lure_hidden_run"]
evasion_techniques: ["window_offscreen_hide", "charcode_eval_obfuscation"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Windows/HTA, 高危权限诱导, HTA-OffscreenPolyglot]
created: 2026-12-07
updated: 2026-12-07
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] HTA_TurkishRFQPolyglot_ce28f64b（2026-12-04 土耳其B2B询价单HTA-Batch多态文件+窗口移出屏幕-32000像素+charCode动态eval）

> **一句话核心结论**：2026-12-04 捕获的 500 KB 土耳其商贸询价诱饵 `Teklif Talebi Özkardeşler Makina Ticaret A.Ş.04-12-2026.hta`，结合 `EXIT /b` 批处理多态头、将窗口缩为 `0×0` 并移至屏外 `(-32000, -32000)` 隐身，辅以大量东亚字符噪音与 3 位十进制 `fromCharCode` 动态 `eval` 隐蔽落地远控。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991` |
| 威胁家族 / 平台 / 日期 | **HTA-OffscreenPolyglot** / Windows/HTA / `2026-12-04` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马]] |
| 原始文件名 / 体积 | `Teklif Talebi Özkardeşler Makina Ticaret A.Ş.04-12-2026.hta` / `500,723` 字节 |
| 静态结构与脚本特征 | `hta_app` |
| 页面标题 | `HcpXyl` |
| 本地样本实体路径 | [ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991.hta](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ce28f64ba424d653/ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991.hta) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ce28f64ba424d653\ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991.hta`) |
| 本地加密归档包（密码 `infected`） | [ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **0×0 屏外隐身 HTA 批处理多态体**：脚本利用算术表达式 `window.resizeTo((4408-4408), (-1589+1589))` 与 `window.moveTo((-26593-5407), (-39106+7106))` 规避简单 `resizeTo(0,0)` 字面匹配，同时夹带 `EXIT /b` 兼容批处理解释器并经 3 位数字串动态解码执行。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`windows_hta_offscreen_polyglot`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`turkish_b2b_rfq_quote_request_lure`
- **对抗规避手法（`evasion_techniques`）**：`hta_batch_exit_b_polyglot`, `window_resize_0_and_moveto_minus_32000`, `cjk_unicode_noise_padding`, `3digit_charcode_eval`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 文件内无可视诱饵或密码 UI：窗口被缩为 0×0 并移出屏幕，页面 display:none，SG 的社工文本层在本文件内不成立；所谓土耳其询价单诱饵只出现在 MD 描述的文件名和邮件层，字节层无法复核。
- **落盘二进制精确校验**：`SHA-256 = ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ce28f64ba424d653/ce28f64ba424d6535d5c75a5db4df9106e2f5cecc3e2f8ebe68ae4c0d5742991.hta)

**实证复核摘要**：500,723 字节 HTA 以恒等算术把窗口缩至 0×0 并移至 (-32000,-32000)、display:none 隐身，再用 fromCharCode 三位十进制串动态 eval 并实例化 ActiveXObject，尾接掺入 CJK 噪声的不透明载荷。批处理多态头、土耳其 RFQ 文件名与最终远控载荷都超出本样本可复核的字节边界。

**本地磁盘实测证据锚点**：
- 实测 window.resizeTo(4408-4408,-1589+1589)=0×0 与 window.moveTo(-26593-5407,-39106+7106)=(-32000,-32000)，配合 display:none 使窗口完全不可见
- String["fromCha"+"rCode"] 拼接后由三位十进制长串动态 eval，解码得到 document.title 赋值与 new ActiveXObject；文件尾部是混入 CJK/控制字节的不透明载荷区

**自查纠偏记录（较旧版报告修正项）**：
- MD 称存在「EXIT /b 批处理多态头」，但实测 magic 显示这是纯 HTA 起始（<htmL Id="qKXbHp"），头部未见批处理段，尾部又是不透明密文，polyglot 结构无法证实
- MD 所称土耳其 B2B 询价单文件名（Teklif Talebi … .hta）及「隐蔽落地远控」结论，在 ground_truth 中找不到对应的文件名和载荷明文，无法复核
- 批次把它归入[高危权限诱导]，但字节中没有任何权限或安装诱导 UI，实际是隐藏窗口的静默执行体
<!-- CLAUDE_AUDIT_END -->
