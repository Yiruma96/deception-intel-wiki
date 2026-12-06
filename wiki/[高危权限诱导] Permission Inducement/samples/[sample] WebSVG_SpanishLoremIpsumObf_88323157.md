---
title: "[sample] WebSVG_SpanishLoremIpsumObf_88323157（2026-07 92.8KB西语文档通知SVG：大量Lorem Ipsum文本投毒+CDATA内联JS数组混淆走私）"
category: 高危权限诱导
platform: Web/SVG
family: SVG-LoremIpsumSmuggle
sha256: 88323157e906eadbbdeb1456c0c45734c2675b322aafafd570591e46f7919caf
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\88323157e906eadb\88323157e906eadbbdeb1456c0c45734c2675b322aafafd570591e46f7919caf.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\88323157e906eadbbdeb1456c0c45734c2675b322aafafd570591e46f7919caf.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-07-23"
attack_surface:
  - web_svg_inline_script_smuggling
coercion_mechanisms:
  - spanish_document_notification_attachment_lure
evasion_techniques:
  - 92kb_lorem_ipsum_bayesian_text_poisoning
  - svg_cdata_obfuscated_js_byte_array
solvable_layers:
  - SG
  - HSDR
  - page-tagger
parent_event: "[事件] VenomRAT假货运SVG附件与ScrubCrypt隐蔽HVNC桌面劫持.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
---

# [sample] WebSVG_SpanishLoremIpsumObf_88323157（2026-07 92.8KB西语文档通知SVG：大量Lorem Ipsum文本投毒+CDATA内联JS数组混淆走私）

> **一句话画像**：2026-07-23 捕获的 92.8 KB 西班牙语电子文档通知 SVG 样本（`Notificación de Documento_37WSU42J.svg`）：正文塞入海量随机拼接的拉丁文 **Lorem Ipsum 贝叶斯文本投毒噪音**稀释安全网关文本分类器置信度，真实恶意逻辑藏于 `<![CDATA[` 内联脚本中通过字节数组解码触发后续下载或钓鱼跳转。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `88323157e906eadbbdeb1456c0c45734c2675b322aafafd570591e46f7919caf` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Web/SVG` / `SVG-LoremIpsumSmuggle` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `Notificación de Documento_37WSU42J.svg_sa.svg` / `2026-07-23` / `92,817` 字节 |
| 静态脚本与结构特征 | `js_obf, svg_container` |
| 本地解包实体路径 | [88323157e906eadbbdeb1456c0c45734c2675b322aafafd570591e46f7919caf.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/88323157e906eadb/88323157e906eadbbdeb1456c0c45734c2675b322aafafd570591e46f7919caf.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\88323157e906eadb\88323157e906eadbbdeb1456c0c45734c2675b322aafafd570591e46f7919caf.svg`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [88323157e906eadbbdeb1456c0c45734c2675b322aafafd570591e46f7919caf.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/88323157e906eadbbdeb1456c0c45734c2675b322aafafd570591e46f7919caf.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\88323157e906eadbbdeb1456c0c45734c2675b322aafafd570591e46f7919caf.zip`) |
| 挂载主事件档案 | [[[事件] VenomRAT假货运SVG附件与ScrubCrypt隐蔽HVNC桌面劫持]] |

## 2. 实际攻击手法与静态逆向实证

- **SVG 容器 + 贝叶斯文本投毒实证**：与 Wave 20 奢华新闻文本投毒 HTML（`7dbfcd67`）跨格式呼应，证实 2026 年攻击者广泛在 HTML/SVG 中填充无害长文本对抗纯 NLP 邮件检测。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_svg_inline_script_smuggling`
  - 诱导/胁迫机制：`spanish_document_notification_attachment_lure`
  - 规避与对抗特征：`92kb_lorem_ipsum_bayesian_text_poisoning, svg_cdata_obfuscated_js_byte_array`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。
