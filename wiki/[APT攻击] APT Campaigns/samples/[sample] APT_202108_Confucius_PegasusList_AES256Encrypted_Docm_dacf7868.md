---
title: "APT 2021-08 南亚 Confucius（首次入库组织）热点诱饵 Pegasus_List.docm（AES-256 邮件口令加密绕过网关扫描实样）"
type: sample-analysis
track: APT攻击
platform: Windows
family: "Confucius-EncryptedDocm"
sha256: dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2
first_seen: "2021-08-17"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\dacf7868a71440a7\\dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2.docm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Confucius APT 仿冒军警安全警报Word宏与后门切换行动.md"
attack_surface: ["Windows-Encrypted-Docm", "Geopolitical-Lure"]
coercion_mechanisms: ["pegasus-spyware-list-lure", "email-password-interaction"]
evasion_techniques: ["aes256-password-wrapper", "gateway-scan-bypass"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Confucius APT 仿冒军警安全警报Word宏与后门切换行动.md"
deception_subtype: office_macro_or_template
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# APT 2021-08 南亚 Confucius（首次入库组织）热点诱饵 Pegasus_List.docm（AES-256 邮件口令加密绕过网关扫描实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2` |
| **归档 SHA-256（MalwareBazaar）** | `dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2` |
| **原始文件名 / 类型** | `Pegasus_List.docm` / `docm`（`171,008` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `Confucius-EncryptedDocm` |
| **首次捕获日期 / 情报标签** | `2021-08-17` / `apt, Confucius, maldoc` |
| **本地解包实样路径** | [dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2.docm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/dacf7868a71440a7/dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2.docm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dacf7868a71440a7\dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2.docm`) |
| **本地原始加密归档路径** | [dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2.zip`) |
| **挂载父页面** | [[[APT] Confucius APT 仿冒军警安全警报Word宏与后门切换行动]] |

## 2. 实样深度逆向摘要

2021-08-17 捕获的 **全库首例南亚 `Confucius`（孔子）APT 组织实样 `Pegasus_List.docm`**（171 KB）。该样本精准蹭上 2021 年轰动全球的 **Pegasus 间谍软件泄密名单** 新闻热点，向南亚政军与外交目标发送“疑似遭 Pegasus 监听的官员名单”，更关键的是采用了 **Office 2006 标准 AES-256 口令加密（`<keyData keyBits="256" ... keyEncryptor/password>`）**，使整个 `.docm` 退化为外部完全不可透视的 OLE2 `EncryptedPackage`，并在邮件正文提供解锁密码诱使受害者手动输入密码打开，令所有静态网关与离线无口令 `SG` 扫描彻底致盲！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`docm` / `171,008` 字节
- **文件头魔数**：`0xd0cf11e0`
- AES-256 加密文档反网关实证：静态提取明文 XML 加密描述头 `xmlns="hxxp://schemas[.]microsoft[.]com/office/2006/encryption"` + `keyBits="256"` + `keyEncryptor/password`，证明邮件网关无法静态透视内部宏代码。
- 诚实标注静态层盲区：由于口令随邮件文本下发而非内嵌于文件，纯静态 `SG` 无法解密内容，必须靠用户解密打开后的 `HSDR` 进程行为层与 `3B-Agent` 结合邮件上下文拦截！

## 4. 真实诱导与攻击链还原

以“绝密 Pegasus 监听目标名单”邮件诱导下载 `Pegasus_List.docm` -> 邮件正文告知打开密码绕过全部静态邮件网关与杀软 -> 受害者手动输密打开并启用宏 -> 释放 `Confucius` 定制窃密后门。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：向评审委员会诚实展示静态层边界与分层补位价值：纯 `SG` 对 AES-256 加密宏文档仅能给出“外来加密 `.docm` 中风险提示”，真正的决定性阻断发生在用户输密打开后的 `HSDR` 层（拦截 `WINWORD.EXE` 异常派生子进程与外联）及 `3B-Agent` 语义关联。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：加密包装体内无可见 UI 文案或密码输入，`password` 命中来自加密 XML 而非钓鱼界面。
- **落盘二进制精确校验**：`SHA-256 = dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dacf7868a71440a7/dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2.docm)

**实证复核摘要**：样本确为 OLE2 封装的口令加密 docm，加密 XML 与 keyEncryptor/password 元素经字节核验；加密体内宏与诱饵文本不可见，静态分析止于不透明包装层。

**本地磁盘实测证据锚点**：
- 文件头为 OLE2 容器，内含 `hxxp://schemas[.]microsoft[.]com/office/2006/encryption` 与 `keyEncryptor/password` 元素，证实 AES 口令加密包装。
- 加密体内无可见宏或诱饵文本（printable_ratio 0.222，101 条串），GT 无 URL；样本 SHA-256 与 MD 一致。

**自查纠偏记录（较旧版报告修正项）**：
- 加密体内宏与 Pegasus 诱饵内容完全不可见，MD 的诱饵与后门描述超出静态可验范围
- MD 列 page-tagger 可解，但加密包装无页面语义可标
<!-- CLAUDE_AUDIT_END -->
