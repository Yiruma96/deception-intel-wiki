---
type: sample-analysis
title: "Windows 2025-11 TrickBot 零宏远程模板注入 .docx（word/_rels/settings.xml.rels 利用超长 9090... + @ 符号 HTTP Userinfo 语法绕过 URL 解析指向 lkbx[.]in 实样）"
track: "密码框诱导"
platform: "Windows"
family: "TrickBot-UserinfoAtSign-DOCX"
sha256: "1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455"
sample_date: "2025-11-05"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1a71a8bc099c9ab4/1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455.doc"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-OOXML-RemoteTemplate-Injection", "Banking-Trojan-Loader"]
coercion_mechanisms: ["zero-macro-docx-auto-template-fetch-lure"]
evasion_techniques: ["http-userinfo-at-sign-url-parser-confusion", "zero-macro-settings-xml-rels-external-template"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2025-11 TrickBot 零宏远程模板注入 .docx（word/_rels/settings.xml.rels 利用超长 9090... + @ 符号 HTTP Userinfo 语法绕过 URL 解析指向 lkbx[.]in 实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`TrickBot-UserinfoAtSign-DOCX` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455` |
| **归档 SHA-256（MalwareBazaar）** | `1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455` |
| **原始样本名 / 格式 / 体积** | `1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455.docx` / `doc` / `329,191` bytes |
| **捕获时间 / 家族标签** | `2025-11-05` / `TrickBot` |
| **本地解压样本路径（永久留存）** | [1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1a71a8bc099c9ab4/1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455.doc) |
| **本地原始加密归档（永久留存）** | [1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-11-05 捕获的 **`TrickBot` 零宏远程模板注入高级 URL 混淆实样**（329 KB `.docx`）。文档表面不含任何 VBA 宏，却在 `word/_rels/settings.xml.rels` 中将外部模板指向一条刻意构造的 RFC-3986 HTTP Userinfo 混淆链接：**`hxxps://.............90909090909009090909090090909009009090900090090099090090909?&@lkbx[.]in/TZAs32?&bandolier`**！传统按域名开头正则提取的网关会错误将前面无意义的 `...909090` 当成主机名并丢弃告警，而 Microsoft Word 底层网络栈严格遵循 RFC 标准，把 `@` 之前全部视为 HTTP 认证用户名并径直连接真正恶意主机 **`lkbx[.]in/TZAs32`** 拉取含宏 `.dotm` 模板植入 `TrickBot` 窃取网银与企业域凭据！

### 实测字节级取证证据
- HTTP Userinfo `@` 符号 URL 混淆铁证：`word/_rels/settings.xml.rels` 目标为 `hxxps://.............909090909090...@lkbx[.]in/TZAs32?&bandolier`（329,191 字节）。

## 3. 端到端诱骗与执行链条

发送零宏 `.docx` 穿透邮件宏管控与正则 URL 过滤 -> Word 打开自动解析 `@` 后真实主机 `lkbx[.]in/TZAs32` 加载远程恶意模板 -> 静默执行植入 `TrickBot` 盗取网银与域凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 必须使用完整 RFC-3986 URI 解析器提取 `settings.xml.rels` 真实 Host（识别含 `@` Userinfo 的异常外链直接 100% 静态判黑）；`HSDR` 阻断 `WINWORD.EXE` 加载外部远程模板并派生进程。
