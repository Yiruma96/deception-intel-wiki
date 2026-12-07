---
title: "ClickFix 假 Google reCAPTCHA 弹窗（滥用阿里云新加坡 OSS 托管二阶段 PowerShell 载荷实样）"
type: sample_analysis
track: ClickFix命令诱导
platform: Web
family: "reCAPTCHA-ClickFix-AliOSS"
sha256: 1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79
first_seen: "2024-11-07"
source_pool: live_malwarebazaar
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake仿Google reCAPTCHA人机校验弹窗分步图文诱开终端粘贴命令.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1882cd2a1c88983b\\1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79.htm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79.zip"
attack_surface: ["ClickFix-clipboard-lure", "cloud-OSS-payload-hosting"]
coercion_mechanisms: ["fake-reCAPTCHA-verification", "dimmed-overlay-step-coercion"]
evasion_techniques: ["trusted-cloud-OSS-hosting", "hidden-textarea-execCommand-copy", "hotlinked-gstatic-reCAPTCHA-logo"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake仿Google reCAPTCHA人机校验弹窗分步图文诱开终端粘贴命令.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# ClickFix 假 Google reCAPTCHA 弹窗（滥用阿里云新加坡 OSS 托管二阶段 PowerShell 载荷实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79` |
| **原始交付文件名 / 归档** | `j0mvnOAe.htm` |
| **归属家族 / 赛道** | `reCAPTCHA-ClickFix-AliOSS` / **ClickFix**（`Windows`） |
| **首次捕获 / 归档日期** | `2024-11-07`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `3,991` 字节 |
| **本地落盘路径（永久留存）** | [1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79.htm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1882cd2a1c88983b/1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79.htm) |
| **本地归档路径** | [1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79.zip) |
| **父级事件档案** | [[[事件] ClearFake仿Google reCAPTCHA人机校验弹窗分步图文诱开终端粘贴命令]] |

## 2. 核心发现摘要

仅 3 KB 却高度凝练的假 Google reCAPTCHA ClickFix 实样 `j0mvnOAe.htm`（`1882cd2a`）。页面直链 Google 官方图标 `www.gstatic.com/recaptcha/api2/logo_48.png`，点击复选框后将背景变暗（`dimmed`）弹出高仿验证操作步骤弹窗，同时借临时 `<textarea>` + `document.execCommand('copy')` 将指向 **阿里云新加坡对象存储（`hxxps://zip-store[.]oss-ap-southeast-1[.]aliyuncs[.]com/v2-sep-baba[.]txt`）**的远程拉取内存执行指令静默塞入剪贴板。

## 3. 逆向与静态结构实证

- 公有云对象存储白域滥用：二阶段脚本文本直接托管在合法 `aliyuncs[.]com` 阿里云新加坡 OSS 桶（`zip-store.oss-ap-southeast-1`），有效穿透基于域名新旧度与信誉库的企业网络出口策略。
- 经典视觉降维打击：3 KB 单页即完成“官方 `gstatic.com` reCAPTCHA Logo + 点击变暗遮罩 `#overlay` + 分步指令弹窗 `#recaptchaPopup` + 隐蔽 `<textarea>` 剪贴板投毒”全套交互闭环。
- 评审委员会多云生态佐证：与 Wave 36 的 GitHub Adoptium、Wave 37 的 `gofile.io` / Google DoubleClick、Wave 38 的 Firebase Storage / `smartforms.dev` / 阿里云 OSS 共同构成**黑产全面寄生合法公有云基础设施**的硬核实证。

## 4. 完整诱导与攻击链还原

进入假 reCAPTCHA 页面点击“我不是机器人” -> 页面弹出 `#recaptchaPopup` 引导按 `Win+R` -> `Ctrl+V` -> `Enter` -> 系统静默从阿里云 OSS 拉取 `v2-sep-baba.txt` 并在 PowerShell 内存中执行二阶段木马。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-ClickFix-Clipboard`, `Web-Cloud-OSS-Payload-Hosting`
- **诱导心理机制**：`google-recaptcha-modal-overlay`, `dimmed-background-forced-steps`
- **对抗逃逸特征**：`alibaba-cloud-oss-whitelist-hosting`, `hidden-textarea-execcommand-copy`, `official-gstatic-recaptcha-logo-hotlink`
- **分层落地判定**：`SG` 针对非 Google 域热链 `gstatic.com/recaptcha/api2/logo_48.png` 且绑定 `execCommand('copy')` 写入含公有云 OSS/Invoke-WebRequest 文本直接判黑；`page-tagger` 捕捉假 reCAPTCHA 弹窗含键盘组合键教学；`HSDR` 与 `3B-Agent` 在 `Win+R` / PowerShell 启动瞬间拦截公有云 `.txt` 远程内存执行。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为 3,991 字节明文 HTML，Magic 字节与脚本尾部均完整可见，SG 静态规则层可直接命中隐藏 textarea 的 document.execCommand('copy') 剪贴板写入与假 reCAPTCHA 遮罩叠层逻辑，无需剔除静态层。
- **落盘二进制精确校验**：`SHA-256 = 1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1882cd2a1c88983b/1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79.htm)

**实证复核摘要**：该样本为 3,991 字节明文 HTML，字节级 SHA-256、文件大小与 Magic 均与落盘台账完全一致。页面以 dimmed 遮罩叠加假 Google reCAPTCHA 弹窗制造『先完成人机校验』的强迫式交互，并通过隐藏 textarea 与 document.execCommand('copy') 将命令静默写入剪贴板，属典型 ClickFix 剪贴板诱导链路。外链均指向阿里云新加坡 OSS 的 v2-sep-baba[.]txt，但该二阶段载荷本体未在 ground_truth 中取回，故原报告『PowerShell 载荷』与 Windows 平台属性只能作为待验证推断，静态可见范围仅限页面级诱骗字节。

**本地磁盘实测证据锚点**：
- 磁盘实测 SHA-256 为 1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79，大小 3,991 字节，Magic 为 3c21444f43545950（即『<!DOCTYPE』），确证为明文 HTML 页面。
- 页面尾部含 document[.]execCommand('copy') 与隐藏 textarea、点击后置 display=block 的 overlay/recaptchaPopup 遮罩层，构成典型的 ClickFix 假人机校验→剪贴板注入链路；has_pwd_input 实测为 false，无密码输入框。
- 全页外链仅 3 条：hxxps://zip-store[.]oss-ap-southeast-1[.]aliyuncs[.]com/v2-sep-baba[.]txt 作为二阶段载荷托管，另有 hxxps://cdnjs[.]cloudflare[.]com 字体与 hxxps://www[.]gstatic[.]com/recaptcha/api2/logo_48[.]png 官方图标热链以增强可信度。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标题与正文称『二阶段 PowerShell 载荷实样』，但 ground_truth 仅含 3,991 字节的 htm 本体，未取回 hxxps://zip-store[.]oss-ap-southeast-1[.]aliyuncs[.]com/v2-sep-baba[.]txt 的内容，故 PowerShell 脚本属性与命令内容均无法字节级验证。
- 原 MD 标注 platform 为 Windows，但落盘样本是浏览器渲染的 HTML 网页本身，ground_truth 中不存在任何 Windows 可执行体或 PowerShell 明文字节，目标平台判定缺少载荷侧佐证。
<!-- CLAUDE_AUDIT_END -->
