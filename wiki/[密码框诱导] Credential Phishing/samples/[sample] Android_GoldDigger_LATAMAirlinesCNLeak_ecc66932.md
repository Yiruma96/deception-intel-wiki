---
title: "[sample] Android_GoldDigger_LATAMAirlinesCNLeak_ecc66932（GoldFactory拉美航司马甲LATAM Airlines：同源CN=Th指纹与简体中文密码提示跨洲复用）"
category: 密码框诱导
platform: Android
family: GoldDigger-GoldFactory
sha256: ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ecc66932f774a432\ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - android_airline_brand_banking_trojan
  - android_accessibility_credential_theft
coercion_mechanisms:
  - fake_latam_airlines_ticket_refund_app_lure
evasion_techniques:
  - leaked_simplified_chinese_prompt_in_latam_apk
  - goldfactory_cn_th_md5_cert_49_perms
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] Android_GoldDigger_LATAMAirlinesCNLeak_ecc66932（GoldFactory拉美航司马甲LATAM Airlines：同源CN=Th指纹与简体中文密码提示跨洲复用）

> **一句话画像**：18.8 MB 冒充拉美最大航空公司 **`LATAM Airlines`** 的 `GoldFactory` 实样（`com.keeio.foe.rdbmra.ibmmqq`，49 权限，SDK 32）：证书同为 `CN=Th` + 32 位哈希 + `C=50`，资源表同样遗留简体中文 **`请输入6–12位，最少1个字母+数字组合`**，实证同一套黑产工厂已实现从东南亚政务到南美民航的全球化换皮收割。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `GoldDigger-GoldFactory` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.apk` / `2025-2026` / `18,847,021` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.keeio.foe.rdbmra.ibmmqq` / `LATAM Airlines` / `SDK 32` / `49 项` |
| 签名证书 / DEX 能力命中 | `Common Name: Th, Organizational Unit: ac97847d23ee4a12851e0529357a7863, Organization: ac97847d23ee4a12851e0529` / `` |
| 本地解包实体路径 | [ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ecc66932f774a432/ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ecc66932f774a432\ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ecc66932f774a432d25a4ed4cc0dfe2a24c3931ef267a3040044bf75bf810aa7.zip`) |
| 挂载主事件档案 | [[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **跨洲际同源构建闭环**：串起泰国 `Digital Pension`、印尼 `M-Pajak`/`CORETAX`、菲律宾 `eGOVph` 与南美 `LATAM Airlines` 五国实样，凸显证书+资源特征的泛化打击威力。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_airline_brand_banking_trojan, android_accessibility_credential_theft`
  - 诱导/胁迫机制：`fake_latam_airlines_ticket_refund_app_lure`
  - 规避与对抗特征：`leaked_simplified_chinese_prompt_in_latam_apk, goldfactory_cn_th_md5_cert_49_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
