---
title: "[sample] Android_GoldDigger_ThaiPensionCNLeak_a936fa31（GoldFactory泰国假政务Digital Pension：泰语无障碍说明内竟泄露简体中文密码规则提示与CN=Th指纹）"
category: 密码框诱导
platform: Android
family: GoldDigger-GoldFactory
sha256: a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a936fa31087089df\a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a936fa31087089dfa99cafc34c175d58cefff05d0cbef4c600dfc80675a2b248.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - android_egov_pension_banking_trojan
  - android_accessibility_ekyc_credential_theft
coercion_mechanisms:
  - thai_government_digital_pension_app_lure
evasion_techniques:
  - leaked_simplified_chinese_password_prompt_in_thai_apk
  - goldfactory_cn_th_md5_cert_fingerprint
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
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
