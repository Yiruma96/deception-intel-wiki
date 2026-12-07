---
title: "macOS 2026-12 AmosStealer C++ 通用胖二进制 Mach-O（全编译期字符串加密 + std::filesystem 递归遍历窃密实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: macOS
family: "AmosStealer-Cpp-FatMachO"
sha256: c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93
first_seen: "2026-12-02"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c69dfd8e46ebea02\\c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["macOS-Fat-MachO-Stealer", "Encrypted-Behavior-Binary"]
coercion_mechanisms: ["fake-dmg-or-clickfix-lure"]
evasion_techniques: ["universal-fat-macho", "compile-time-string-encryption"]
solvable_layers: ["HSDR"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# macOS 2026-12 AmosStealer C++ 通用胖二进制 Mach-O（全编译期字符串加密 + std::filesystem 递归遍历窃密实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93` |
| **归档 SHA-256（MalwareBazaar）** | `c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93` |
| **原始文件名 / 类型** | `amos_e0stmozypv2fv7xs.macho` / `macho`（`723,072` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `AmosStealer-Cpp-FatMachO` |
| **首次捕获日期 / 情报标签** | `2026-12-02` / `AMOS, AmosStealer, Mach-O, machO, macOS, MioLab, stealer` |
| **本地解包实样路径** | [c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c69dfd8e46ebea02/c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c69dfd8e46ebea02\c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.macho`) |
| **本地原始加密归档路径** | [c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.zip`) |
| **挂载父页面** | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实样深度逆向摘要

2026-12-02 实时捕获的 723 KB **`AmosStealer` 原生 C++ 通用胖二进制 Mach-O**（`amos_e0stmozypv2fv7xs.macho`，魔数 `0xcafebabe`）。与早期明文 AppleScript 版 `AMOS` 形成鲜明代际演进对比：**本二进制经编译期全量字符串加密，静态扫描竟提取不到任何一条 `osascript`、`keychain`、`curl` 或 URL 明文字面量**，仅保留 C++17 标准库符号 **`std::__1::__fs::filesystem::recursive_directory_iterator`** 用于直接调用系统底层文件遍历 API 静默搜刮浏览器配置与加密钱包目录，大幅抬高纯静态字符串规则的失效门槛！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`macho` / `723,072` 字节
- **文件头魔数**：`0xcafebabe`
- 零明文静态字符串对抗实证：723 KB `0xcafebabe` 胖二进制中 `display dialog`/`keychain`/`http` 等敏感字面量全部归零，静态字符串规则彻底失效。
- 原生 C++17 文件树递归窃密：导入表保留 `libc++.1.dylib` + `recursive_directory_iterator` / `directory_iterator` 符号，直接本地遍历受害者 `$HOME/Library/`。

## 4. 真实诱导与攻击链还原

由假安装包或 ClickFix 终端粘贴落地并赋予执行权 -> 运行期在内存中解密全部敏感路径与 AppleScript 模板 -> 弹假密码框并借 `recursive_directory_iterator` 席卷浏览器、钱包与文档文件外传。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：强力证明静态字符串扫描在 2026 编译期加密 Mach-O 面前必然出现盲区：必须依靠 `HSDR` 运行期行为监控（未公证二进制递归读取 `~/Library/Application Support/Google/Chrome`、钥匙串与钱包目录）与 `page-tagger` 弹窗检测协同兜底。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — ground_truth 中 has_pwd_input=false 且无任何 UI 文本或页面串，SG 不可解。
- **落盘二进制精确校验**：`SHA-256 = c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c69dfd8e46ebea02/c69dfd8e46ebea022ac512d9596fe5b1345bcd631815f0e759ea2e941d80df93.macho)

**实证复核摘要**：723 KB 胖 Mach-O 采用编译期字符串加密，ground_truth 仅暴露 Apple entitlement plist，无 URL、命令或 UI 密码框明文；静态边界为不透明二进制，按严苛口径由密码框诱导改判 silent_infostealer_dropper，仅保留哈希/entitlement 级 HSDR 可解性。

**本地磁盘实测证据锚点**：
- magic_hex=cafebabe000000020100000700000003 表明其为双架构胖 Mach-O，size=723072、printable_ratio=0.001、binary_string_count=987
- interesting_strings 仅见 com[.]apple[.]security[.]get-task-allow 与 temporary-exception/plist 片段，urls 与 ui_pwd_hits 均为空

**自查纠偏记录（较旧版报告修正项）**：
- 归入[密码框诱导]但 ground_truth 无 ui_pwd_hits/has_pwd_input 证据，应下沉为静默窃密子轨
- MD 所列 page-tagger 等页面层能力缺乏对应 UI 明文，全字符串加密使行为仅可达边界
<!-- CLAUDE_AUDIT_END -->
