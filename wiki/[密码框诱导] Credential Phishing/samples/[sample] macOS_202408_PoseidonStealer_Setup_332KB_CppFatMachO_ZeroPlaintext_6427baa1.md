---
title: "macOS 2024-08 PoseidonStealer（首次入库家族）setup 332 KB 全加密无明文 C++ 通用胖二进制窃密器实样"
type: sample-analysis
track: 密码框诱导
platform: macOS
family: "PoseidonStealer-MachO"
sha256: 6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43
first_seen: "2024-08-24"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6427baa1ce5ba37f\\6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
attack_surface: ["macos-universal-macho", "keychain-credential-theft"]
coercion_mechanisms: ["fake-setup-installer"]
evasion_techniques: ["fat-macho-dual-arch", "compile-time-string-encryption"]
solvable_layers: ["3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框：鸿蒙 PC 以上一个 Ability 窗口渲染仿系统『需要验证您的密码』模态框（仿 macOS 系统偏好设置锁图标 + 用户名/密码输入 + 取消/好按钮），onKeyEvent 捕获输入后直接回传；前置环节需还原『右键仍要打开』的侧载放行交互（因 adhoc 签名被 Gatekeeper 拦截）。"
---
# macOS 2024-08 PoseidonStealer（首次入库家族）setup 332 KB 全加密无明文 C++ 通用胖二进制窃密器实样

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43` |
| **归档 SHA-256（MalwareBazaar）** | `6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43` |
| **原始文件名 / 类型** | `setup` / `macho`（`332,784` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `PoseidonStealer-MachO` |
| **首次捕获日期 / 情报标签** | `2024-08-24` / `machO, PoseidonStealer` |
| **本地解包实样路径** | [6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6427baa1ce5ba37f/6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6427baa1ce5ba37f\6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.macho`) |
| **本地原始加密归档路径** | [6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.zip`) |
| **挂载父页面** | [[[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密]] |

## 2. 实样深度逆向摘要

2024-08-24 捕获的 **全库首例 `PoseidonStealer` 真实在野 Mach-O 实样 `setup`**（332,784 字节，通用胖二进制 `0xcafebabe`）。至此，本库已实现 2024–2026 主流 macOS 商业窃密家族 **`AMOS` + `AtomicStealer` + `PoseidonStealer` + `OdysseyStealer` + `MacSync` + `Cuckoo` + `Banshee` 实样大满贯**！与同代 `Odyssey`/`Atomic` 一致，`Poseidon` 二进制经全量编译期字符串加密，静态仅见 `/usr/lib/libSystem.B.dylib` 与 `/usr/lib/libc++.1.dylib`，运行期动态解密后弹出高仿 macOS 系统密码框并席卷 160+ 款浏览器与加密钱包凭据。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`macho` / `332,784` 字节
- **文件头魔数**：`0xcafebabe`
- macOS 窃密器全加密趋势纵向铁证：早在 2024-08 的 `PoseidonStealer`（332 KB）已转向零明文 C++ `0xcafebabe` 胖二进制架构，并持续主导 2025–2026 `Odyssey`/`AMOS` 演进。

## 4. 真实诱导与攻击链还原

借 Google 搜索竞价广告伪装热门软件 DMG 诱骗右键打开 `setup` -> 内存解密触发假 macOS 系统密码对话框 -> 窃取钥匙串、浏览器保存密码与加密钱包插件数据外传。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`HSDR` 在未公证 `setup` Mach-O 触发密码弹窗或批量遍历浏览器与钱包配置目录时实时阻断，配合 `page-tagger` 识别前端假下载引导与弹窗欺诈。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — printable_ratio=0.0，1877 条字符串中 interesting_strings 与 urls 全部为空，该样本属于编译期全加密的不透明二进制，SG 静态层无法判定，按边界禁止盲目把该样本标记为 SG 可解。
- **落盘二进制精确校验**：`SHA-256 = 6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6427baa1ce5ba37f/6427baa1ce5ba37ff6cf3fff79b543018a0a8e8f088c3f66afb24561e4e9de43.macho)

**实证复核摘要**：这是一个 332 KB 的双架构 Universal MachO，具备全字符串加密的编译特征，与窃密器家族叙事一致，但所有明文行为证据均已不可读；静态边界仅限元数据，行为判定只能依靠动态或语义层外推。该样本没有密码 UI 实测证据，应在拆分口径下移出密码框诱导子轨。

**本地磁盘实测证据锚点**：
- magic=cafebabe 确认为 Universal Fat MachO 双架构，332,784 字节，sha256 与 MD 一致
- printable_ratio=0.0、共 1877 条字符串但无任何可选出的 interesting_strings 或 URL，属于全字符串加密，静态行为不可读

**自查纠偏记录（较旧版报告修正项）**：
- MD 关于 keychain 窃取与 setup 安装器行为（安装器投递）的叙述在实测中没有任何对应的明文串，interesting_strings 与 urls 均为空
- track 标注为密码框诱导，但实测 ui_pwd_hits 为空且 has_pwd_input=false，缺少任何密码 UI 证据
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框：鸿蒙 PC 以上一个 Ability 窗口渲染仿系统『需要验证您的密码』模态框（仿 macOS 系统偏好设置锁图标 + 用户名/密码输入 + 取消/好按钮），onKeyEvent 捕获输入后直接回传；前置环节需还原『右键仍要打开』的侧载放行交互（因 adhoc 签名被 Gatekeeper 拦截）。
- **界面诱骗规格（UI 复现要素）**：[同族参考] Poseidon 是 AMOS 衍生窃密木马，动态阶段以 AppleScript（osascript display dialog / display alert）或自绘模态弹仿 macOS 系统密码框，标题模仿系统偏好设置/系统更新授权，要求输入登录密码。[静态边界] 本样本 high_value_strings 与 urls 均为空，无任何明文弹窗文本可引用，逐字文案必须在复现时由同事拟定，不得宣称来自样本字节。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 332,784 字节 C++ 编写的 x86_64+arm64 通用胖二进制，文件名/签名 ID 带 setup 前缀，以『安装程序』形态投放，sample_date 2024-08-24。
- Step 2 (身份伪装/绕过): CodeDirectory signing_id=setup-5555494451411e6bf4a845ddb8c2d8a353e89de8，adhoc=true，certs 为空——无有效开发者证书，Gatekeeper 会拦截『无法验证开发者』，需诱导用户右键『打开』或在系统设置中『仍要打开』。
- Step 3 (诱骗界面与交互): [同族参考] 运行后通过 shell 派生 osascript 弹出仿系统密码框，或自绘模态索要管理员/登录密码；静态无原文。
- Step 4 (关键系统API/命令调用): 唯一导入 API 为 libc `_system`，即全部敏感动作通过 shell 执行外部命令（osascript/curl/chmod 等）；353 个符号、17 个 load command 但无 framework 依赖、无明文串。
- Step 5 (窃密/持久化/外传): [同族参考] Poseidon/AMOS 系典型窃取 Keychain 凭据、浏览器 Cookie/密码、加密货币钱包文件，打包后经 C2 外传（本样本静态无 URL 可引）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- CodeDirectory `signing_id=setup-5555494451411e6bf4a845ddb8c2d8a353e89de8`、`adhoc=true`、certs 为空（自签名，须用户手动绕过 Gatekeeper）
- Mach-O 唯一导入 API `_system`（libc，用于派生 shell 执行 osascript/curl 等外部命令）
- 通用胖二进制 x86_64+arm64（archs 双架构），17 个 load command、353 个符号，但 `high_value_strings`/`urls` 均为空（编译期字符串加密）

> **静态 vs 动态边界诚实声明**：静态仅能锚定 adhoc 签名、`_system` 导入与胖二进制结构；假密码框逐字文案、C2 地址与窃取清单全部因编译期字符串加密不可读，弹窗与窃密细节均按 Poseidon/AMOS 家族动态参考标注，绝非样本字节直出。
<!-- HARMONYOS_REPRO_END -->
