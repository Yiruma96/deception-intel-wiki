---
type: sample-analysis
title: "Windows 2025-11 TrickBot 零宏远程模板注入 .docx（word/_rels/settings.xml.rels 利用超长 9090... + @ 符号 HTTP Userinfo 语法绕过 URL 解析指向 lkbx[.]in 实样）"
track: 其他用户行为诱骗
platform: Windows
family: "TrickBot-UserinfoAtSign-DOCX"
sha256: 1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455
sample_date: "2025-11-05"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1a71a8bc099c9ab4/1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455.doc"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["ooxml_container_loader", "banking_trojan_delivery"]
coercion_mechanisms: ["zero_macro_auto_template_lure"]
evasion_techniques: ["userinfo_at_sign_url_confusion", "zero_macro_external_template"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含可验证 SG 信号：urls 与 ui_pwd_hits 均为空，实测仅得 ZIP 条目元数据，无明文外链可定级。
- **落盘二进制精确校验**：`SHA-256 = 1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1a71a8bc099c9ab4/1a71a8bc099c9ab4d4c65431aa2190690ee0be76536c430e1acaf79254b4a455.doc)

**实证复核摘要**：静态仅确认样本为 OOXML 文档容器，模板注入所依赖的外部关系条目未被提取器解析，MD 描述的 userinfo 混淆链接无法在字节层复现；按无 UI 密码框的投递器归入静默窃密子轨，属元数据加行为边界级结论。

**本地磁盘实测证据锚点**：
- magic_hex 504b0304 + apk_entries=23 证实为 OOXML 压缩容器，dex_count=0、total_dex_bytes=0，与扩展名 .doc 不一致
- urls、a11y_and_perm_hits、packer_hits 均为空，远程模板外链与后续载荷在实测字节中未出现

**自查纠偏记录（较旧版报告修正项）**：
- 扩展名 .doc 但 magic_hex 为 504b0304，实为 OOXML/ZIP 容器（23 个条目）
- MD 所述 settings.xml.rels 超长 9090…@userinfo 外链 lkbx[.]in 未出现在 ground_truth 的 urls 中，无法复现
- track 标密码框诱导，但 ui_pwd_hits 为空、无任何登录框控件证据
<!-- CLAUDE_AUDIT_END -->
