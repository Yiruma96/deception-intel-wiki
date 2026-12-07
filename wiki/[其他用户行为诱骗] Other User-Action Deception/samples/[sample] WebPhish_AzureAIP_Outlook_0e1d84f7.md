---
title: "[sample] WebPhish_AzureAIP_Outlook_0e1d84f7（仿冒Outlook与Azure AIP外交定向HTML密码窃取附件）"
category: 密码框诱导
platform: Web
family: AzureAIP-DiplomacyPhish
sha256: 0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada
first_seen: 2026-09-30
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\0e1d84f7df558a05\\0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.zip"
attack_surface: ["html_attachment_lure", "fake_outlook_login_splash"]
coercion_mechanisms: ["salary_lure_title", "login_splash_transition"]
evasion_techniques: ["offline_local_html_attachment", "base64_embedded_blob"]
solvable_layers: ["page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 密码框诱导, AzureAIP-DiplomacyPhish]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WebPhish_AzureAIP_Outlook_0e1d84f7（仿冒Outlook与Azure AIP外交定向HTML密码窃取附件）

> **一句话核心结论**：2.62 MB 定向外交 HTML 附件，预填匈牙利外交部官员邮箱，先播放 3 秒 Outlook 登录过渡动画再以模糊 PDF 文档诱骗在假 Azure AIP 密码框输入口令，借合法表单平台 `formcarry[.]com` 外传并在收到确认后取消模糊以掩盖窃密。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada` |
| 威胁家族 / 平台 | **AzureAIP-DiplomacyPhish** / Web/HTML |
| 捕获日期（MalwareBazaar） | `2026-09-30` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 伪造Microsoft Azure信息保护与Outlook登录动画HTML附件定向窃取外交政务凭据]] |
| 原始样本名 / 体积 | `Peace Negotiations between Russia and Ukraine.html` / `2,619,517` 字节 |
| 本地样本实体路径 | [0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0e1d84f7df558a05/0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0e1d84f7df558a05\0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.html`) |
| 本地加密归档包（密码 `infected`） | [0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **目标身份与诱饵伪装**：文件名 `Peace Negotiations between Russia and Ukraine.html`，HTML `<title>` 为 `Salary. New rules for accrual in the EU`；表单中直接硬编码预填目标外交官账号 `Laszlo.Tudesze@mfa.gov.hu`（同步写入可见 `#username` 与隐藏 `#username2` 字段）。
- **分阶段视觉与交互欺骗**：脚本内置 1 秒步进定时器依次展示 `"Signing in..."` → `"Verifying credentials..."` → `"Opening mailbox..."` 的 `.outlook-splash-layout` 过场动画，随后隐藏过场并显示仿冒 **Microsoft Azure Information Protection** 的文档解密登录卡片，底层以 CSS 滤镜模糊展示 2.6 MB 内嵌 PDF 图像（`#xxx`）。
- **防空提交与合法 SaaS 通道回传**：提交事件校验口令长度不足 4 位即弹出 `"Incorrect password."` 并重聚焦输入框；通过后以 `XMLHttpRequest` 将凭据 POST 至合法第三方表单服务 `hxxps://formcarry[.]com/s/FJIv01quska`。
- **窃密后状态闭环**：监听返回体包含 `"Thank You!"` 时立即隐藏登录遮罩、设置 `backgroundDoc.style.filter = "none"` 并恢复正文滚动，使受害者误认为密码已合法解锁加密 PDF。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` | 离线/非微软域 HTML 同时出现 Outlook/Azure AIP 品牌文案、预填企业邮箱与 `<input type="password">` | **直接命中** |
| `HSDR` | 监测本地 HTML 源页面向 `formcarry[.]com` 等第三方 SaaS 表单域提交含口令字段的跨源 POST | **直接命中** |
| `3B-Agent` | 语义识别“离线 HTML 附件要求输密码解锁 Azure AIP PDF 并提交外部表单”的架构悖论 | **直接命中** |
| `SG` | 静态离线 HTML 需结合文档级特征（预填邮箱+表单外联），单一哈希易随目标邮箱变化 | 辅助 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`web_html_attachment_phish`, `fake_m365_azure_aip_modal`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`prefilled_target_email`, `fake_login_splash_animation`, `blurred_document_unlock_lure`, `min_password_length_validation`
- **对抗规避手法（`evasion_techniques`）**：`offline_local_html_attachment`, `legitimate_saas_form_exfil_formcarry`, `post_submit_unblur_deception`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `3B-Agent`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, 3B-Agent` — urls 为空且 has_pwd_input=false，凭据捕获与外传端点均未以明文形式出现，核心逻辑疑似编码在尾部 base64 大块中，SG 缺少可依赖的静态特征串，因此不判定为含 SG。
- **落盘二进制精确校验**：`SHA-256 = 0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0e1d84f7df558a05/0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada.html)

**实证复核摘要**：该 2.62 MB 的本地 HTML 附件以『欧盟工资新政』为诱饵，内置伪造 Outlook 登录过渡动画样式，主体逻辑疑似封装于尾部 base64 大块，属于离线附件式社交工程投递件。基于 has_pwd_input=false 与 urls=[] 的静态边界，未发现任何 UI 密码框或外传端点，因此按严苛口径改判为无可见密码 UI 的静默窃密/投递子轨；MD 所述的 Azure AIP 密码框与 formcarry[.]com 外传链路尚待字节级复核。

**本地磁盘实测证据锚点**：
- 该样本为 2,619,517 字节的明文本地 HTML（printable_ratio=0.999），SHA-256=0e1d84f7df558a05afe6c9484b246f374032f35fdf8de962c4690412eeeaeada 与 MD 记录一致；text_head 含标题『Salary. New rules for accrual in the EU』及 outlook-splash-layout 等伪造登录过渡样式类。
- 实测 has_pwd_input=false、urls=[]，ui_pwd_hits 仅 cvv/bank；text_tail 为大段疑似 base64 字符块，未见可静态验证的凭据表单或外传端点。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称伪造 Azure AIP 密码框并实施最小密码长度校验；而 ground_truth 实测 has_pwd_input=false，未检出任何密码输入框。
- MD 称借 formcarry[.]com 表单平台外传；但 ground_truth 的 urls 为空数组，外传端点尚未得到字节级证实。
- MD 所述的预填外交官邮箱、3 秒动画时长、模糊 PDF 解锁及提交后取消模糊等细节均未在 ground_truth 中体现；ui_pwd_hits 仅命中 cvv/bank，语义更接近金融字段，而非 Azure/Outlook 登录框。
- MD 的 platform 字段『Web/HTML』不属于标准枚举（批次标记为 E8-PLATFORM-NONSTANDARD），现已规范化为 canonical_platform=Web。
<!-- CLAUDE_AUDIT_END -->
