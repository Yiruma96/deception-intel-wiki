---
title: "[sample] WebPhish_DruckDiscountOrder_143f262b（仿德国印刷电商DruckDiscount24订单11086381发票附件HTML钓鱼样本）"
category: 密码框诱导
platform: Web/HTML
family: Invoice-HTMLPhish
sha256: 143f262b1a6bcf4a5ec07737396b613d9c700bfa41286da367c9580fe5d71bc8
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\143f262b1a6bcf4a\143f262b1a6bcf4a5ec07737396b613d9c700bfa41286da367c9580fe5d71bc8.html"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\143f262b1a6bcf4a5ec07737396b613d9c700bfa41286da367c9580fe5d71bc8.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - web_order_confirmation_html_phish
coercion_mechanisms:
  - stolen_german_print_order_11086381_invoice_lure
evasion_techniques:
  - legitimate_brand_social_footer_links_camouflage
solvable_layers:
  - page-tagger
  - 3B-Agent
parent_event: "[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] WebPhish_DruckDiscountOrder_143f262b（仿德国印刷电商DruckDiscount24订单11086381发票附件HTML钓鱼样本）

> **一句话画像**：3.3 KB 德语企业印刷采购订单钓鱼 HTML（标题 `Dokument`，伪装 `DruckDiscount24.de` 订单 `11086381`）：正文刻意保留真实商户 `haeuserdruck[.]de`、Xing 与 YouTube 官链作信任背书，混淆并掩护账单查阅跳转钓鱼页。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `143f262b1a6bcf4a5ec07737396b613d9c700bfa41286da367c9580fe5d71bc8` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `Invoice-HTMLPhish` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `143f262b1a6bcf4a5ec07737396b613d9c700bfa41286da367c9580fe5d71bc8.html` / `2025-2026` / `3,366` 字节 |
| 静态提取外链（已脱敏） | `hxxp://www.haeuserdruck.de, hxxp://www.xing.com/companies/buch-undoffsetdruckereihäuserkg, hxxp://www.youtube.com/user/wwwdruckdiscount24` |
| 本地解包实体路径 | [143f262b1a6bcf4a5ec07737396b613d9c700bfa41286da367c9580fe5d71bc8.html](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/143f262b1a6bcf4a/143f262b1a6bcf4a5ec07737396b613d9c700bfa41286da367c9580fe5d71bc8.html) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\143f262b1a6bcf4a\143f262b1a6bcf4a5ec07737396b613d9c700bfa41286da367c9580fe5d71bc8.html`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [143f262b1a6bcf4a5ec07737396b613d9c700bfa41286da367c9580fe5d71bc8.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/143f262b1a6bcf4a5ec07737396b613d9c700bfa41286da367c9580fe5d71bc8.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\143f262b1a6bcf4a5ec07737396b613d9c700bfa41286da367c9580fe5d71bc8.zip`) |
| 挂载主事件档案 | [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **大量真实官链稀释恶意 URL 特征**：单看 URL 列表多数为合法企业官链，体现现代商业账单钓鱼的“高信誉上下文包裹”特征。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_order_confirmation_html_phish`
  - 诱导/胁迫机制：`stolen_german_print_order_11086381_invoice_lure`
  - 规避与对抗特征：`legitimate_brand_social_footer_links_camouflage`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
