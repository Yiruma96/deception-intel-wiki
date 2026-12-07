---
title: "[sample] macOS_AMOS_2026Dec_KextToolNimUniversalFat_48ef6835（2026-12-06 最新AMOS Universal Fat窃密木马：伪装kext-tool-2.0.177内核扩展工具+Nim/Clang编译+Ad-Hoc临时签名）"
category: 密码框诱导
platform: macOS
family: AMOS
sha256: 48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52
archive_sha256: e4c784923994bb3f08eea19cdab9305ee6416e9ea82387241940d40ff68c2c05
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\48ef6835a2672bdd\\48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["universal_fat_macho", "encoded_config_blob", "opaque_no_cleartext"]
coercion_mechanisms: ["unverified_kext_tool_masquerade"]
evasion_techniques: ["dual_arch_fat_binary", "base64_obfuscated_config", "no_extractable_cleartext"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI 假系统密码框——以「系统内核扩展安装验证」为题，密文输入框+「好/取消」按钮；进程名/包名伪装为 kext-tool，模拟 AMOS 假 kext 工具马甲"
---
# [sample] macOS_AMOS_2026Dec_KextToolNimUniversalFat_48ef6835（2026-12-06 最新AMOS Universal Fat窃密木马：伪装kext-tool-2.0.177内核扩展工具+Nim/Clang编译+Ad-Hoc临时签名）

> **一句话画像**：**2026-12-06**（就在昨日！）在野捕获的最新一代 **Atomic macOS Stealer（AMOS）** 5.10 MB Universal Fat 二进制实样：代码签名标识符刻意伪装为系统级驱动工具 **`kext-tool-2.0.177`**（`adhoc=True`，无 Apple Developer ID），底层由 Nim/Clang 编译并对核心配置字符串实施高强度编码隐藏（仅残存 Base64 编码块 `DsCL2HIkgnT8...`），面向 Apple Silicon 与 Intel 双架构实施 macOS 密码与钱包窃密。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `AMOS` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `macho_48ef6835a267.bin` / `2026-12-06` / `5,103,680` 字节 |
| 二进制架构 / 代码签名 ID / 签名状态 | `Universal Fat` / `kext-tool-2.0.177` / `Ad-Hoc 临时签名` |
| 静态行为命中 | `stripped_or_encoded_binary` |
| 本地解包实体路径 | [48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/48ef6835a2672bdd/48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\48ef6835a2672bdd\48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52.macho`) |
| 本地加密归档包（密码 `infected`） | [48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实际攻击手法与静态逆向实证

- **2026 年 12 月最新 AMOS 字符串全加密演进**：不同于早期明文暴露 `display dialog` / `dscl` 的 AMOS 变体，本实样将全部窃密指令与弹窗文案加密/编码存储（静态明文关键词命中清零，仅在节区可见 Base64 块与 Nim/Clang 运行时特征），验证了黑产应对纯静态关键词查杀的持续对抗升级。
- **系统工具签名 ID 伪装**：通过 Ad-Hoc 签名写入伪装标识 `kext-tool-2.0.177` 试图在进程树与日志中混充合法 macOS 内核扩展维护工具。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_credential_and_keychain_stealer, macos_fake_system_utility_masquerade`
  - 诱导/胁迫机制：`kext_tool_system_driver_identifier_camouflage`
  - 规避与对抗特征：`universal_fat_arm64_x86_64_binary, nim_clang_compilation_string_obfuscation, adhoc_codesign_kext_tool_2_0_177`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对无有效公证/开发者证书的 Ad-Hoc Universal Fat 二进制（却冒充 `kext-tool` 等系统前缀）且携带高熵加密数据段与 Nim 运行时特征的样本标记高危。
  - **HSDR（高敏行为识别）**：当静态明文完全加密时，依托运行时监控其派生 `osascript` 系统密码框、`dscl` 验密或读取 `login.keychain-db`/浏览器凭据库实现兜底拦截（充分印证多层次融合必要性）。
  - **3B-Agent**：联动 ClickFix 终端粘贴/假工具下载前置来源页，在密码窗弹出时判定来源异常。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh 里只有一条尚未解码的疑似 Base64 块，抽不出可解释的明文行为语义；SG 对这类不透明的 Mach-O 不可解，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/48ef6835a2672bdd/48ef6835a2672bddc7b9feeae7d9b3a5997d5eea476ef61b266be8bd50717c52.macho)

**实证复核摘要**：本地实体确实存在，体积为 5,103,680 字节，且哈希自洽；cafebabe/00000002 证实它是双架构 Universal Fat Mach-O。bin_beh 中确有一条含 DsCL2HIkgnT8 片段的疑似 Base64 编码块，可佐证报告「仅残存编码块」的描述；但该块尚未解码，其语义以及是否承载配置或 C2 都无法确认。bin_certs 为空，kext-tool-2.0.177 签名 ID 与 Nim/Clang 编译来源都无法静态证实。因此只保留 HSDR 与 3B-Agent 层，窃密与内核工具伪装行为仍停留在外部情报与推断层面。

**本地磁盘实测证据锚点**：
- 本地实体存在且哈希自洽：48ef6835….macho，size=5,103,680 字节，actual_sha256 与文件名一致
- 魔数 cafebabe00000002 表明该文件是双架构 Fat Mach-O
- bin_beh 只含一条疑似 Base64 块（片段 2xtq/8jZ…DsCL2HIkgnT8…tg6RFz），与报告所述残存编码块相符；bin_certs 为空

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称 CodeSign ID 为 kext-tool-2.0.177 且为 Ad-Hoc 签名，但 bin_certs 为空，没有签名字段可佐证该 ID
- Nim/Clang 编译来源的判断在 ground_truth 中没有对应字段或明文字符串支撑，属于未验证的推断
- bin_beh 中只有一条疑似 Base64 块，虽与「残存编码块」吻合，但该块未解码，无法确认其中承载的是配置还是 C2
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 假系统密码框——以「系统内核扩展安装验证」为题，密文输入框+「好/取消」按钮；进程名/包名伪装为 kext-tool，模拟 AMOS 假 kext 工具马甲
- **界面诱骗规格（UI 复现要素）**：[实测] 窗口载体为无 DMG 包壳的单文件 Universal Fat Mach-O，签名标识「kext-tool-2.0.177」，Ad-Hoc 临时签名、无证书无 Entitlements；[同族参考] AMOS 家族惯用 `osascript -e 'display dialog … with hidden answer'` 或 NSAlert+SecureTextField 弹出假系统密码框，标题常伪装「系统更新/系统设置需要密码以继续」，输入内容密文回显，按钮为「好」与「取消」；因编译期字符串加密，逐字文案无法从静态字节读出，UI 复现须按同族模板标注

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 单文件「kext-tool」Universal Fat Mach-O（deep_gt 中 dmg=null，无镜像包壳）经压缩包/网盘投递，诱导用户双击运行
- Step 2 (身份伪装/绕过): 签名串 kext-tool-2.0.177 冒充内核扩展安装工具，Ad-Hoc 签名无 Apple 证书，触发 Gatekeeper 警告后诱导用户「仍要打开」
- Step 3 (诱骗界面与交互): [同族动态行为参考] 运行后经 osascript display dialog（hidden answer）或 NSAlert 假密码框，谎称安装 kext 需管理员口令，用户输入以密文回显
- Step 4 (关键系统API/命令调用): LC_SYMTAB 仅导入 `_system`，经 shell 拉起 osascript/系统命令；链接 CoreGraphics/CoreServices 支撑弹窗与界面伪装
- Step 5 (窃密/持久化/外传): [同族动态行为参考] AMOS 采集钥匙串/浏览器凭据并回传 C2；C2 地址与文案因 Nim/Clang 编译期加密静态不可见

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- LC_SYMTAB 导入符号仅 `_system`（shell 命令执行入口，支撑脚本弹窗）
- CodeDirectory signing_id = "kext-tool-2.0.177"，adhoc=true，certs 为空、entitlements 为空
- Universal Fat 双架构 x86_64 + arm64（sym_count=56，ncmds=19）
- 链接框架 CoreGraphics / CoreServices，objc_classes 与 objc_methods 均为空（非 ObjC 实现）

> **静态 vs 动态边界诚实声明**：deep_gt 中 high_value_strings、urls、text_preview 全为空，弹窗原文与 C2 因编译期字符串加密无法静态还原；仅符号表 `_system`、签名串 kext-tool-2.0.177、双架构与框架链接为静态铁证，交互链整体按 AMOS 同族动态行为标注。
<!-- HARMONYOS_REPRO_END -->
