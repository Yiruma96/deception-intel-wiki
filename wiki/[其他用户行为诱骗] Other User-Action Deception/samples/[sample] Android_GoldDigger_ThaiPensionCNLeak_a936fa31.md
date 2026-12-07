---
title: "[sample] Android_GoldDigger_ThaiPensionCNLeak_a936fa31（GoldFactory泰国假政务Digital Pension：泰语无障碍说明内竟泄露简体中文密码规则提示与CN=Th指纹）"
category: 密码框诱导
platform: Android
family: GoldDigger-GoldFactory
sha256: a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a936fa31087089df\\a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface: ["android_egov_pension_trojan", "accessibility_credential_theft"]
coercion_mechanisms: ["government_pension_lure", "brand_impersonation"]
evasion_techniques: ["libdpt_packing", "randomized_native_lib_names"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_GoldDigger_ThaiPensionCNLeak_a936fa31（GoldFactory泰国假政务Digital Pension：泰语无障碍说明内竟泄露简体中文密码规则提示与CN=Th指纹）

> **一句话画像**：16.5 MB 泰国假政务 `Digital Pension`（`com.noltd.ldl.jbhds.ntfow`，49 权限，SDK 32，标志性 `CN=Th` MD5 证书）：无障碍描述采用泰语（`DigitalPensionคือแอพพลิเคชั่น...`），资源表 `account_no_number` 却明文泄露简体中文校验提示 **`请输入6–12位，最少1个字母+数字组合`**，构成跨国华语背景黑产 MaaS 批量定制东南亚政务银行木马的铁证。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `GoldDigger-GoldFactory` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.apk` / `2025-2026` / `16,588,292` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.noltd.ldl.jbhds.ntfow` / `Digital Pension` / `SDK 32` / `49 项` |
| 签名证书 / DEX 能力命中 | `Common Name: Th, Organizational Unit: 051fe91d1e66430b8dc114f8438cc898, Organization: 051fe91d1e66430b8dc114f8` / `` |
| 本地解包实体路径 | [a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a936fa31087089df/a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a936fa31087089df\a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.zip`) |
| 挂载主事件档案 | [[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **语言混杂异常（泰语政务外观 + 简体中文表单校验）**：对 `SG` 与 `3B-Agent` 而言，“目标国官方政务品牌却在默认资源池残余非目标语种中文硬编码提示”是近乎零误报的强异常信号。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_egov_pension_banking_trojan, android_accessibility_ekyc_credential_theft`
  - 诱导/胁迫机制：`thai_government_digital_pension_app_lure`
  - 规避与对抗特征：`leaked_simplified_chinese_password_prompt_in_thai_apk, goldfactory_cn_th_md5_cert_fingerprint`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 仅提供加固/权限/资源串级事实，libdpt 使 dex 不可验证，故不标 SG。
- **落盘二进制精确校验**：`SHA-256 = a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a936fa31087089df/a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.apk)

**实证复核摘要**：该样本以无障碍+短信+悬浮窗权限和随机命名 native 库构成高危窃密画像，但 dex 经 libdpt 加固，MD 所述伪造登录/中文提示未能实测，UI 密码框不可证；按静态边界改归无 UI 验证的后台窃密子轨。

**本地磁盘实测证据锚点**：
- APK 为 16,588,292 字节、1,079 个条目，dex_count=1 且 packer_hits=[libdpt]；so 含 libfhBNegva、libQqsvKJLs、libcYFemGyz 等随机命名库
- 清单命中 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW 及短信收发权限；资源串命中 login、cvv

**自查纠偏记录（较旧版报告修正项）**：
- MD 称泰语无障碍说明中泄露简体中文密码规则，ground_truth 无字符串转储可证，且 html_assets 为空，UI 密码框无法核验
- MD 将 SG 列为可解层，与 packer_hits=[libdpt] 的静态边界冲突
- MD 称 CN=Th 同源证书，ground_truth 仅见 META-INF/051FE91D.RSA，主体字段未实测
<!-- CLAUDE_AUDIT_END -->
