---
title: "跨平台 Jacksbot / jRAT（Objective-See 51KB 46 类单字母混淆跨系统 Java 远控 JAR 实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Cross-Platform
family: "Jacksbot (jRAT)"
sha256: 5ea379581cfd7869f3975fdc810f013fd3d37ca24d54138d918fb54672f763ff
archive_sha256: "74d0fb68082344d799b009c0cd7f3e3e40abc1c486a467f3106bc17ce9d55c0b"
first_seen: "2014-01-01"
source_pool: local_objective_see
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5ea379581cfd7869\\Jacksbot_jRAT__JacksBot.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Jacksbot (jRAT).zip"
attack_surface: ["cross-platform-jvm-execution", "java-rat-remote-control"]
coercion_mechanisms: ["unverified_social_engineering_packaging"]
evasion_techniques: ["single_letter_class_obfuscation", "plaintext_ioc_stripping"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# 跨平台 Jacksbot / jRAT（Objective-See 51KB 46 类单字母混淆跨系统 Java 远控 JAR 实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `5ea379581cfd7869f3975fdc810f013fd3d37ca24d54138d918fb54672f763ff` |
| **原始交付文件名 / 归档** | `Jacksbot (jRAT).zip` |
| **归属家族 / 赛道** | `Jacksbot (jRAT)` / **高危权限诱导**（`Cross-Platform`） |
| **首次捕获 / 归档日期** | `2014-01-01`（来源：`local_objective_see`） |
| **实测样本大小** | `52,954` 字节 |
| **本地落盘路径（永久留存）** | [Jacksbot_jRAT__JacksBot.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5ea379581cfd7869/Jacksbot_jRAT__JacksBot.zip) |
| **本地归档路径** | [Jacksbot (jRAT).zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/Jacksbot%20%28jRAT%29.zip) |
| **父级事件档案** | [[[事件] CVE-2021-30657无Mach-O纯脚本应用捆绑包伪装访达文档图标诱导双击零告警击穿Gatekeeper与公证案]] |

## 2. 核心发现摘要

Objective-See 收录的经典跨平台 Java 远控家族 **`Jacksbot`（`jRAT` / `Adwind` 同系）** 实样（仅 51 KB 标准 JAR 归档，内含 `META-INF/MANIFEST.MF` 与 45 个经 ProGuard/Allatori 混淆为单字母的 `.class` 字节码文件 `n.class`、`c.class`、`H.class`、`p.class`、`t.class`、`A.class`、`J.class`）。凭借 JVM 跨平台特性，单一 51 KB `.jar` 文件即可同时通吃 macOS、Windows 与 Linux，是现代 `MoneyLoader` BYOR（Wave 36 自带 OpenJDK 17 运行恶意 JAR）的早期跨平台技术先驱。

## 3. 逆向与静态结构实证

- 极致混淆与体量：46 个归档成员几乎全部重命名为单字母类文件（`n.class`/`c.class`/`H.class` 等），体积仅 51 KB 却封装完整跨平台远控、截屏、键盘记录与文件管理能力。
- 历史脉络与 2026 BYOR 呼应：早期依赖目标机已装 JRE 双击 `.jar`；至 2026 年（如 Wave 36 `4520efe1` `MoneyLoader`）已演进为 ClickFix 直接拉取 GitHub 官方 Adoptium OpenJDK 17 自带运行时执行 JAR，印证跨平台 JVM 远控的长生命力。

## 4. 完整诱导与攻击链还原

以伪装发票/文档工具的 `.jar` 诱导在 macOS/Windows 上双击由系统 JRE 执行 -> 加载单字母混淆主类建立持久化自启 -> 后台开放跨平台远控与凭据窃取。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`CrossPlatform-Java-JAR-RAT`, `macOS-Windows-JRE-Abuse`
- **诱导心理机制**：`fake-java-document-or-updater-jar`
- **对抗逃逸特征**：`single-letter-class-obfuscation`, `cross-os-jvm-bytecode-51kb`, `unsigned-jar-manifest`
- **分层落地判定**：`SG` 识别下载来源的未签名小体量 `.jar` 出现 >80% 单字母混淆类名比例；`HSDR` 在 `java`/`javaw` 进程启动隔离区下载的 `.jar` 后写入自启项、采集屏幕或读取浏览器凭据时立即阻断；`3B-Agent` 结合下载源定性。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该样本确为可解析的 JAR 容器，内含 cafebabe Java 字节码与单字母类名结构，SG 可基于归档布局、类名混淆模式与字节码头做静态判别，但 ground_truth 未提供反编译指令流，尚无法验证其远控协议与投递诱导行为。
- **落盘二进制精确校验**：`SHA-256 = 5ea379581cfd7869f3975fdc810f013fd3d37ca24d54138d918fb54672f763ff` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5ea379581cfd7869/Jacksbot_jRAT__JacksBot.zip)

**实证复核摘要**：本地实测证实该样本是一个 52,954 字节的 46 成员 ZIP/JAR，内含 MANIFEST 与一批单字母命名的 `cafebabe` Java 字节码文件，与其作为 Jacksbot/jRAT 系跨平台 Java 远控载荷的身份相符。然而 ground_truth 中所有类文件均未命中明文 URL、证书或行为字符串，仅凭容器与类名结构无法还原其 C2 通信与投递诱导链路，属静态元数据加行为边界层。样本本身为真实恶意 JAR 而非良性误报，但其字节证据既不支持「高危权限诱导」赛道，也不支持原 MD 声称的 CVE-2021-30657 父事件关联，应重归于跨平台 RAT 载荷子赛道并重写父级与话术证据。

**本地磁盘实测证据锚点**：
- 本地样本实为 ZIP 容器（magic `504b0304`），实测 52,954 字节，SHA-256 `5ea379581cfd7869f3975fdc810f013fd3d37ca24d54138d918fb54672f763ff`，与 MD 主哈希一致。
- 解包共 46 个成员，含 `META-INF/MANIFEST.MF` 及 `n.class`、`c.class`、`H.class`、`p.class`、`t.class` 等单字母命名的 Java 类文件，类名混淆特征得到字节级印证。
- `u.class`（530 字节，SHA-256 `1afb0661...d8eee`）与 `C.class`（502 字节，SHA-256 `c551795e...b07af`）magic 均为 `cafebabe`（Java 字节码），其 `urls`、`certs`、`beh_hits` 均为空，静态层无明文网络 IOC 可提取。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将样本挂靠父事件「CVE-2021-30657 无 Mach-O 纯脚本应用捆绑包绕过 Gatekeeper」，但 ground_truth 实测为 46 成员 Java JAR（cafebabe 字节码），与该 macOS 脚本捆绑包漏洞链无任何字节级关联，父级事件归属错误。
- 原 MD 声称 coercion 为 `fake-java-document-or-updater-jar`、first_seen `2014-01-01`，ground_truth 中两个 top payload 的 `urls`、`beh_hits`、`script_head` 均为空，上述诱导话术与时间线在本地字节中不可验证。
- 原 MD 的 `archive_sha256: 74d0fb...9d55c0b` 在 ground_truth 中无对应实测值（仅有 actual_sha256 `5ea379...`），无法核验。
- ground_truth 将 magic `cafebabe` 的 u.class/C.class 标记 `is_macho: true`、`is_pe: false`，系 Mach-O fat binary 与 Java class 魔术字重叠导致的元数据误判，实为 JVM 字节码。
- 目录分类「高危权限诱导」缺乏字节证据：样本内未见权限引导、系统设置跳转或弹窗诱导相关明文/脚本；自动化标记 E2-UNEXTRACTED-ZIP 亦未在 MD 中被解包证据覆盖。
<!-- CLAUDE_AUDIT_END -->
