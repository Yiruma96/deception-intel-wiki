---
title: "Windows TA577 / QakBot 商业签名 MSI Noteswx.msi（WiX 进程外托管自定义动作落地实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "TA577 (QakBot / Quakbot)"
sha256: 8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce
first_seen: "2024-01-25"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8db0b8f45f726a96\\8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce.zip"
attack_surface: ["code_signed_msi", "wix_installer"]
coercion_mechanisms: ["valid_signature_trust", "installer_elevation_consent"]
evasion_techniques: ["commercial_code_signing_cert", "wix_msi_packaging"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows TA577 / QakBot 商业签名 MSI Noteswx.msi（WiX 进程外托管自定义动作落地实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce` |
| **原始交付文件名 / 归档** | `Noteswx.msi` |
| **归属家族 / 赛道** | `TA577 (QakBot / Quakbot)` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2024-01-25`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,540,096` 字节 |
| **本地落盘路径（永久留存）** | [8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8db0b8f45f726a96/8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce.msi) |
| **本地归档路径** | [8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce.zip) |
| **父级事件档案** | [[[事件] Latrodectus加载器借版权投诉云链接投递初始访问木马]] |

## 2. 核心发现摘要

勒索前置初始访问巨头 **`TA577`**（曾长期主导 `QakBot` 与 `Pikabot` 分发）的商业签名 1.50 MB WiX MSI 实样 `Noteswx.msi`（`8db0b8f4`，配对同团伙 `Pikabot` `Noteac.js` `74b1ea0f`）。样本完整嵌入标准 WiX 多步安装向导本地化 XML（`BrowseDlg_Title`、`EulaDlg_Title`、`MaintenanceTypeDlg`），并依托有效数字签名与进程外托管动作 **`zzzzInvokeManagedCustomActionOutOfProcW`** 静默加载 `QakBot` 核心 DLL。

## 3. 逆向与静态结构实证

- 完整标准 WiX UI 外衣 + 托管进程外执行：内置正规软件向导文案（`Please wait while the Setup Wizard updates [ProductName]`）配合 `zzzzInvokeManagedCustomActionOutOfProcW` 与 `CustomAction.config`，与 2026 `Latrodectus`（`17014299`）呈现一脉相承的初期访问工程体系。
- 携带有效代码签名（`signed`），绕过常规未签名拦截。

## 4. 完整诱导与攻击链还原

TA577 借邮件会话劫持回复历史业务邮件投递 `Noteswx.msi` -> 借有效签名与正规向导外观诱骗双击 -> 托管进程外动作静默释放并注入 `QakBot` 窃取企业邮箱会话链继续横向鱼叉并下发勒索软件。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-Abused-CodeSigning-Cert`, `Windows-MSI-ManagedCustomAction`
- **诱导心理机制**：`email-thread-hijack-msi-lure`, `valid-signature-trust-abuse`
- **对抗逃逸特征**：`commercial-code-signed-msi`, `out-of-proc-managed-customaction-wix`, `1.5mb-wix-standard-ui-camouflage`
- **分层落地判定**：`SG` 结合签名信誉新度 + 托管进程外 `CustomAction` 落地特征检测；`HSDR` 在 `msiexec` 托管子进程向合法系统进程执行注入或读取 Outlook PST/会话时立即阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — printable_ratio=0.0 且无任何明文行为串，静态层无法提取可用语义特征，不满足 SG 标注条件。
- **落盘二进制精确校验**：`SHA-256 = 8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8db0b8f45f726a96/8db0b8f45f726a963b34410c74194e0b40f6720561731e8242ee60a8a7d7e3ce.msi)

**实证复核摘要**：该样本为哈希一致的 WiX 打包、SSL[.]com EV 代码签名的 Windows MSI，身份与 TA577/QakBot 投递器定位相符，属真实恶意样本而非良性 RMM。但 printable_ratio=0.0 且无明文行为串，静态仅能确认签名与安装包形态，托管自定义动作及载荷投递属行为侧推断，证据表述须按 opaque_binary_behavior_only 边界重写。

**本地磁盘实测证据锚点**：
- SHA-256 与实际字节一致（8db0b8f4…e3ce），文件为 OLE/MSI（magic d0cf11e0），printable_ratio=0.0，interesting_strings 仅见 WiX 本地化与 SSL[.]com 证书链（如 hxxp://crls[.]ssl[.]com/SSLcom-SubCA-EV-CodeSigning-RSA-4096-R3[.]crl），无明文 C2/载荷串。
- 签名链明示 SSL[.]com EV Code Signing（hxxp://cert[.]ssl[.]com/SSLcom-SubCA-EV-CodeSigning-RSA-4096-R3[.]cer），与 MD 所称商业签名 MSI 相符；托管自定义动作与投递链无法由静态字节单独证实。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称字节级逆向证实托管自定义动作与载荷投递，但 ground_truth 实测字符串仅见 WiX 本地化与 SSL[.]com 证书链，无 C2/载荷明文串，深度行为结论超出静态可证边界。
- 该样本为非 APK（REM_NON_APK），置于 APK 导向的高危权限诱导批次；Windows 侧仅体现安装/UAC 同意诱导，与 Android 权限诱导口径存在差异。
<!-- CLAUDE_AUDIT_END -->
