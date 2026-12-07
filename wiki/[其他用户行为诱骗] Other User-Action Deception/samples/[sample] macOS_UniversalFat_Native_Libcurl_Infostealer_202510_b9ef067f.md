---
title: "macOS 2025-10 极简 66KB Universal Fat 原生 libcurl 表单窃密载荷实样（b9ef067f）"
type: sample_analysis
track: 其他用户行为诱骗
platform: macOS
family: "macOS-Libcurl-Infostealer"
sha256: b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e
archive_sha256: "e7d308ae21f7ac664b7d17c4eb67134b8e2253fa6374614d04a44bc29147b930"
first_seen: "2025-10-25"
source_pool: local_malwarebazaar_mac
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b9ef067ffa09d325\\7642f7bcd50f72ae34bfc24a29c8f294d257918d5bf3acdad800fc10a16e686d.curl"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e.zip"
attack_surface: ["universal_fat_macho_binary", "opaque_static_boundary"]
coercion_mechanisms: ["none_verifiable_opaque_payload"]
evasion_techniques: ["universal_fat_binary", "no_extractable_behavior_strings", "unsigned_binary"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# macOS 2025-10 极简 66KB Universal Fat 原生 libcurl 表单窃密载荷实样（b9ef067f）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e` |
| **原始交付文件名 / 归档** | `7642f7bcd50f72ae34bfc24a29c8f294d257918d5bf3acdad800fc10a16e686d.curl` |
| **归属家族 / 赛道** | `macOS-Libcurl-Infostealer` / **密码框诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2025-10-25`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `67,632` 字节 |
| **本地落盘路径（永久留存）** | [7642f7bcd50f72ae34bfc24a29c8f294d257918d5bf3acdad800fc10a16e686d.curl](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b9ef067ffa09d325/7642f7bcd50f72ae34bfc24a29c8f294d257918d5bf3acdad800fc10a16e686d.curl) |
| **本地归档路径** | [b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e.zip) |
| **父级事件档案** | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 核心发现摘要

2025-10-25 捕获的 66 KB `Universal Fat` 原生 C++ macOS 窃密体（`b9ef067f`，原始提交带 `.curl` 标识）。区别于通过 `do shell script "curl ..."` 暴露命令行参数的 AppleScript 窃密器，本样本直接动态链接系统 `/usr/lib/libcurl.4.dylib`，以进程内 API（`_curl_easy_init`、`_curl_formadd`、`_curl_easy_perform`）静默构造 `multipart/form-data` 外传压缩窃密包，彻底消除 `curl` 子进程命令行日志。

## 3. 逆向与静态结构实证

- 原生 `libcurl` 无子进程外传：导入表显式调用 `/usr/lib/libcurl.4.dylib` 的 `_curl_easy_init`、`_curl_easy_setopt`、`_curl_formadd`、`_curl_formfree`、`_curl_slist_append`、`_curl_easy_perform`，规避基于 `execve("/usr/bin/curl")` 命令行监控的传统 EDR 规则。
- 极简双架构裁剪体：66 KB `cafebabe00000002` Universal Fat 二进制（涵盖 Intel + Apple Silicon），高度裁剪且未含 Apple Developer ID 商业签名。
- 架构演进意义：与 Wave 30–35 中大量 `osascript` + `curl` 脚本形成技术互补，证明 2025–2026 年 macOS 窃密器正出现“轻量级原生 `libcurl` API 化”以躲避命令行审计的分支。

## 4. 完整诱导与攻击链还原

由前置 ClickFix 或无签名 DMG 释放并拉起 66 KB 双架构原生窃密体 -> 进程内读取凭据/会话文件并打包 -> 直接调用 `libcurl` `_curl_formadd` 发起静默 HTTP 表单外传，不产生任何 `/usr/bin/curl` 子进程。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-Native-MachO-Infostealer`, `macOS-Multipart-HTTP-Exfil`
- **诱导心理机制**：`staged-credential-exfiltration-payload`
- **对抗逃逸特征**：`universal-fat-binary`, `native-libcurl-no-shell-spawn`, `compact-66kb-stripped-cpp`
- **分层落地判定**：`SG` 标记无商业签名却高频导入 `libcurl` 表单上传接口的极简 Universal Fat 可执行体；`HSDR` 依托内核级文件访问与网络套接字归属（不依赖子进程命令行），在无签名进程读取敏感凭据目录后立即发起外联 POST 时精准阻断；`3B-Agent` 关联前置投放链路定性。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本为 Universal Fat Mach-O，bin_beh 与 bin_certs 均为空，无可提取明文行为字符串且无签名链，按零信任原则禁止主张 SG 静态层，自动化 E7-SG-OVERCLAIM-OPAQUE-MACHO 初筛与实测一致。
- **落盘二进制精确校验**：`SHA-256 = b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b9ef067ffa09d325/7642f7bcd50f72ae34bfc24a29c8f294d257918d5bf3acdad800fc10a16e686d.curl)

**实证复核摘要**：实测确认样本为 67,632 字节的 Universal Fat Mach-O，无签名证书，且 bin_beh 为空——在现有取证数据下没有任何可读行为字符串，属典型不透明编译二进制。报告中的 libcurl 表单外发、multipart 上传与分阶段凭据窃取等结论均无法由 ground_truth 佐证，SG 层主张属过度声明，应改写为仅基于哈希、格式与来源池的有限结论。诚实边界下该样本只能保留 HSDR/3B-Agent 行为层可解性，其诱骗子类在静态层面不可判定；须补充反汇编或动态行为取证后再定赛道归属。

**本地磁盘实测证据锚点**：
- magic ca fe ba be 00 00 00 02 对应 Universal Fat Mach-O 容器（2 个架构切片），实测 67,632 字节，SHA-256 b9ef067ffa09d325a7e378f5495b405d2a6c798795df64ae7cf2fffd8dd2ed4e 与报告一致
- bin_certs 为空数组，样本不含任何代码签名证书
- bin_beh 为空数组，未提取到任何明文行为字符串，静态行为面完全不可见

**自查纠偏记录（较旧版报告修正项）**：
- 报告将 SG 列入 solvable_layers，但 ground_truth 的 bin_beh/bin_certs 均为空，无任何静态字节可支撑 SG 命中，属对不透明二进制的过度声明
- 报告所述 libcurl 表单外发、multipart HTTP、staged credential exfiltration、native-no-shell-spawn 与 66KB stripped C++ 等结论，均无 ground_truth 字符串或反汇编证据支撑，本次无法复现
- 报告标题及「密码框诱导」赛道归属所蕴含的诱骗 UI 行为，在样本中无可验证痕迹，应降级为来源池推断
<!-- CLAUDE_AUDIT_END -->
