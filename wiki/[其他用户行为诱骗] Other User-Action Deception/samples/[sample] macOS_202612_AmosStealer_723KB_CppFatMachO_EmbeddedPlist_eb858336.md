---
title: "macOS 2026-12 AmosStealer 723 KB 全加密 C++ 胖二进制（内嵌 Apple PropertyList 声明 + 零明文 C2 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: macOS
family: "AmosStealer-Cpp-FatMachO"
sha256: eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c
first_seen: "2026-12-02"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\eb858336090d83a9\\eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["macOS-C++-stealer", "embedded-entitlements-plist"]
coercion_mechanisms: ["unverified-utility-dmg-lure"]
evasion_techniques: ["compile-time-string-encryption", "embedded-entitlement-plist"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# macOS 2026-12 AmosStealer 723 KB 全加密 C++ 胖二进制（内嵌 Apple PropertyList 声明 + 零明文 C2 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c` |
| **归档 SHA-256（MalwareBazaar）** | `eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c` |
| **原始文件名 / 类型** | `amos_npdobmmptp4f1a27.macho` / `macho`（`723,072` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `AmosStealer-Cpp-FatMachO` |
| **首次捕获日期 / 情报标签** | `2026-12-02` / `AMOS, AmosStealer, Mach-O, machO, macOS, MioLab, stealer` |
| **本地解包实样路径** | [eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/eb858336090d83a9/eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\eb858336090d83a9\eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.macho`) |
| **本地原始加密归档路径** | [eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.zip`) |
| **挂载父页面** | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实样深度逆向摘要

2026-12-02 实时捕获的 723 KB **`AmosStealer` 自动化产线变种 `amos_npdobmmptp4f1a27.macho`**（`0xcafebabe` 通用胖二进制，同日批量生成 `amos_gfirnuju57umlktk.macho` 等多态哈希）。二进制在 Mach-O `__TEXT,__info_plist` 段内嵌标准 Apple `PropertyList-1.0.dtd` XML 以伪装规范桌面应用元数据，但全部密码弹窗文案与 C2 地址均经编译期全量加密，仅暴露 `libc++.1.dylib` 与 `libSystem.B.dylib` 基础链接。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`macho` / `723,072` 字节
- **文件头魔数**：`0xcafebabe`
- **提取网络指标（已去活）**：`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`
- 编译期加密 + 内嵌 Plist 规范化伪装：723,072 字节双架构胖二进制保留合法 `<!DOCTYPE plist ... PropertyList-1.0.dtd>` 段，却隐藏全部敏感字符串。

## 4. 真实诱导与攻击链还原

由假下载页或 ClickFix 终端粘贴落地运行 -> 内存解密触发 macOS 密码弹窗与钥匙串/浏览器/钱包窃密。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`HSDR` 在未公证 `0xcafebabe` 二进制尝试读取 `login.keychain-db` 或遍历浏览器/加密钱包目录时实时拦截，联动 `page-tagger` 识别假系统弹窗。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 仅验证到内嵌 Apple 权限声明 plist，主体代码编译期全字符串加密，无 UI 密码框明文，SG 不可解。
- **落盘二进制精确校验**：`SHA-256 = eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/eb858336090d83a9/eb858336090d83a97d9b9b9aa024b16b949c88487f839215031afedac063694c.macho)

**实证复核摘要**：小体积 C++ 胖 Mach-O 窃密体，仅静态可读内嵌 Apple 权限声明段，主体代码与 C2 均编译期加密；伪造密码框属未验证推断，静态边界为元数据加少量明文字符串。

**本地磁盘实测证据锚点**：
- 内嵌 plist 含 com[.]apple[.]security[.]get-task-allow 及 temporary-exception[.]files[.]absolute-path[.]read-only / mach-lookup[.]global-name 特权声明
- 723,072 字节胖 Mach-O、printable_ratio=0.001、仅 987 条串，无明文 C2 或密码弹窗文案，主体为全字符串加密

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称伪造工具 DMG 执行诱导，实测仅见权限声明 plist 与零明文 C2，无诱导界面或密码框字节证据
<!-- CLAUDE_AUDIT_END -->
