---
title: "[sample] WinJS_MetaStealer_2026Apr_5MB_DocumentPDF72_31ef50ba（2026-04-01 MetaStealer 5.92MB巨型双扩展名脚本Document.PDF_72.js：内嵌巨量Base64壳体规避网络查杀窃取凭据）"
category: 密码框诱导
platform: Windows/JS
family: MetaStealer
sha256: 31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131
archive_sha256: 518eac5f923bb9347564de92cd788f5147029a3657c79656d201c38b0d2d937c
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\31ef50baf936f130\31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.js"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - windows_wscript_bloated_js_stealer
  - b2b_document_double_extension_lure
coercion_mechanisms:
  - fake_pdf_72_document_js_attachment_lure
evasion_techniques:
  - 5_92mb_bloated_base64_shellcode_js
  - embedded_x64_stub_base64_dSCLRSiL
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] WinJS_MetaStealer_2026Apr_5MB_DocumentPDF72_31ef50ba（2026-04-01 MetaStealer 5.92MB巨型双扩展名脚本Document.PDF_72.js：内嵌巨量Base64壳体规避网络查杀窃取凭据）

> **一句话画像**：**2026-04-01** 捕获的 **`MetaStealer`** **5.92 MB 巨型自包含 JScript 实样 `Document.PDF_72.js`**：文件名借 `.PDF_72` 伪造商业 PDF 编号附件，文本内直接嵌入数兆字节 Base64 编码的二进制窃密壳（可见典型 x64 指令序列 Base64 片段 `dSCLRSiLTSSKXRBQ...`），脱离外部下载依赖即可离线在宿主机展开 `MetaStealer` 收割浏览器、邮箱与钱包凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/JS` / `MetaStealer` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Document.PDF_72.js` / `2026-04-01` / `5,924,778` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `js, MetaStealer` |
| 本地解包实体路径 | [31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.js](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/31ef50baf936f130/31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.js) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\31ef50baf936f130\31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.js`) |
| 本地加密归档包（密码 `infected`） | [31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\31ef50baf936f13029b00ff5ee131b8a81144108152f7cf00ee027ff54479131.zip`) |
| 挂载主事件档案 | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实际攻击手法与静态逆向实证

- **离线自包含 5.92 MB 脚本规避网络 IOC 拦截**：不依赖可能失效的外部下载域名，直接把完整二阶段二进制编码进 `.js` 附件内，同时以近 6 MB 文本体积绕过部分脚本引擎的体积截断阈值。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_wscript_bloated_js_stealer, b2b_document_double_extension_lure`
  - 诱导/胁迫机制：`fake_pdf_72_document_js_attachment_lure`
  - 规避与对抗特征：`5_92mb_bloated_base64_shellcode_js, embedded_x64_stub_base64_dSCLRSiL`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接阻断文件名含 `.PDF_` 伪装且体积超过 1 MB、内嵌超长 Base64 连续块的 `.js` 附件。
  - **HSDR（高敏行为识别）**：实时阻断 `wscript.exe` 解析大体积 `.js` 落盘或内存注入 `MetaStealer` 读取浏览器凭据。
  - **3B-Agent**：针对假借 PDF 文档投递 `.js` 附件的商贸邮件给出阻断提示。
