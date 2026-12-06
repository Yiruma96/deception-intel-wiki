---
title: "[sample] WebSVG_StrelaStealer_180SpacePwdForm_720f11a3（2025-07 StrelaStealer 180空格伪.xls后缀SVG：内嵌真实密码框+预填目标邮箱jon.uriona@bullhost.es）"
category: 密码框诱导
platform: Web/SVG
family: StrelaStealer-SVGPhish
sha256: 720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\720f11a333da3595\720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-07-15"
attack_surface:
  - web_svg_foreignobject_password_form
  - filename_trailing_whitespace_extension_hiding
coercion_mechanisms:
  - fake_purchase_order_table_unlock_lure
  - prefilled_victim_corporate_email_input
evasion_techniques:
  - 180_trailing_spaces_hiding_svg_after_xls
  - inline_svg_html_password_input_exfil_ddgh_ge
solvable_layers:
  - page-tagger
  - 3B-Agent
  - SG
  - HSDR
parent_event: "[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] WebSVG_StrelaStealer_180SpacePwdForm_720f11a3（2025-07 StrelaStealer 180空格伪.xls后缀SVG：内嵌真实密码框+预填目标邮箱jon.uriona@bullhost.es）

> **一句话画像**：2025-07-15 捕获的 `StrelaStealer` 关联钓鱼 SVG 实样（`Bullhost_PO2025-789.xls[180+空格].svg`，17.8 KB）：在文件名 `.xls` 后插入 **180 余个连续空格**将真实 `.svg` 后缀挤出操作系统和邮件客户端视野，正文绘制采购单表格并在 SVG 内直接嵌入真实 **`<input type="email" value="jon.uriona@bullhost.es">` + `<input type="password">`** 表单向 `ddgh[.]ge/xls/` 回传企业邮箱凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/SVG` / `StrelaStealer-SVGPhish` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `Bullhost_PO2025-789.xls                                                         ` / `2025-07-15` / `17,893` 字节 |
| 静态脚本与结构特征 | `pwd_input, form_xhr, svg_container` |
| 静态提取外链（已脱敏） | `hxxps://ddgh.ge/xls/` |
| 本地解包实体路径 | [720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/720f11a333da3595/720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\720f11a333da3595\720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.svg`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.zip`) |
| 挂载主事件档案 | [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |

## 2. 实际攻击手法与静态逆向实证

- **超长空格隐藏后缀 + SVG 内联真密码框双重实证**：打破“SVG 仅作跳转或下载壳”的误区，直接以矢量图格式在浏览器离线渲染完整预填邮箱密码表单，绕过邮件 HTML 过滤网关。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_svg_foreignobject_password_form, filename_trailing_whitespace_extension_hiding`
  - 诱导/胁迫机制：`fake_purchase_order_table_unlock_lure, prefilled_victim_corporate_email_input`
  - 规避与对抗特征：`180_trailing_spaces_hiding_svg_after_xls, inline_svg_html_password_input_exfil_ddgh_ge`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `3B-Agent` + `SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
