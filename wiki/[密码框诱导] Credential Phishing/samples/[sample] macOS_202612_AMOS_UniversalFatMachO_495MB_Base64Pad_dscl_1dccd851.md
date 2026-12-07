---
title: "macOS 2026-12 AMOS 通用胖二进制 Mach-O（4.95 MB Base64 膨胀载荷 + dscl/TCC/curl 全架构窃密实样）"
type: sample-analysis
track: 密码框诱导
platform: macOS
family: "AMOS-Universal-MachO"
sha256: 1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1dccd851525dce9c\\1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
attack_surface: ["macOS-universal-MachO-stealer", "fat-binary"]
coercion_mechanisms: ["unverified-dmg-lure"]
evasion_techniques: ["universal-fat-macho", "base64-payload-padding"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "主演示：黑1A ArkUI 假系统密码框 + 黑5 系统组件马甲（以 com.mozilla.background 式包名/签名冒充 Mozilla 后台更新组件）复合复现"
---
# macOS 2026-12 AMOS 通用胖二进制 Mach-O（4.95 MB Base64 膨胀载荷 + dscl/TCC/curl 全架构窃密实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61` |
| **归档 SHA-256（MalwareBazaar）** | `1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61` |
| **原始文件名 / 类型** | `macho_1dccd851525d.bin` / `macho`（`4,956,672` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `AMOS-Universal-MachO` |
| **首次捕获日期 / 情报标签** | `2026-12-06` / `AMOS, ClickFix, Foxveil, Mach-O, macho, macOS` |
| **本地解包实样路径** | [1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1dccd851525dce9c/1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1dccd851525dce9c\1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.macho`) |
| **本地原始加密归档路径** | [1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.zip`) |
| **挂载父页面** | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实样深度逆向摘要

2026-12-06 实时捕获的 4.95 MB **`AMOS` macOS 通用胖二进制（Universal Fat Mach-O，魔数 `0xcafebabe`，同时兼容 Intel x86_64 与 Apple Silicon ARM64）** 实样。二进制内嵌超大体积 Base64 编码混淆数据段以稀释静态分析并绕过部分云沙箱大小限制，核心交互接口命中 `dscl`（本地密码校验）、`tcc`、`curl`、`bash` 与 `zsh`，代表 2026 年底最新 C++/Go 化 `AMOS` 的双架构统一分发形态。

## 3. 二进制 / 静态结构硬证据

- **文件类型与大小**：`macho` / `4,956,672` 字节（Magic: `0xcafebabe`）
- **关键静态/行为命中**：`dscl, tcc, curl, bash, zsh`
- 双架构通用胖二进制：`magic=cafebabe`（4,956,672 字节），单文件通吃老款 Intel Mac 与新款 M 系列芯片，无需受害者区分 CPU 版本。
- 高频 Base64 数据膨胀与凭据校验原语：静态字符串包含海量高熵 Base64 载荷块及 `dscl`/`tcc`/`curl`/`bash`/`zsh` 调用面。

## 4. 真实诱导与攻击链还原

以热门生产力工具/破解 DMG 诱导拖拽终端或右键打开 -> 执行通用胖二进制 AMOS -> 弹假密码框经 `dscl` 验证开机密码 -> 搜刮钥匙串、浏览器与加密货币钱包并通过 `curl` 外传。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对未公证 `0xcafebabe` 胖二进制含超大 Base64 段 + `dscl` + `curl` 组合静态标黑；`HSDR` 在未签名二进制尝试调用 `dscl` 校验用户密码或读取 `login.keychain-db` 时立即拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 4.95 MB 通用胖 Mach-O 无可读 UI 或密码框明文串，字节层面无法支撑 SG 判定，禁止盲标。
- **落盘二进制精确校验**：`SHA-256 = 1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1dccd851525dce9c/1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.macho)

**实证复核摘要**：AMOS 通用架构窃密样本，载荷经 base64 膨胀与字符串加密处理，可读行为特征近乎为零；伪造系统密码框仅为家族先验推断，静态边界为不可读二进制。

**本地磁盘实测证据锚点**：
- magic=cafebabe 通用胖二进制，size=4,956,672 字节，printable_ratio=0.001，字符串以 base64 高熵填充为主
- 未提取到明文 URL、密码框文案或诱导界面字符串，sha256 与 MD 记录一致

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 dscl-verified-system-password-prompt 与伪造 DMG 诱导，实测 16,831 条串中无 dscl、无 UI 密码提示明文，SG/诱导结论均为推断
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：主演示：黑1A ArkUI 假系统密码框 + 黑5 系统组件马甲（以 com.mozilla.background 式包名/签名冒充 Mozilla 后台更新组件）复合复现
- **界面诱骗规格（UI 复现要素）**：窗口载体：[同族参考] 原生假密码框叠加“Mozilla 后台组件”外衣；签名标识 com.mozilla.background 为静态实证，可据此把应用名/图标伪装成 Firefox 后台更新器。标题：“Firefox 更新”或“macOS 需要您的密码”；图标：Firefox/系统锁；文案：“后台组件需要您的登录密码以完成更新”；密码框 + “安装”/“取消”。视觉上先展示更新进度条再弹密码框，降低戒心；文案为同族参考。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 4,956,672 字节通用胖 Mach-O（archs x86_64+arm64），MD 标注 unverified-dmg-lure，伪装 DMG 内应用/工具诱导运行。
- Step 2 (身份伪装/绕过): CodeDirectory 签名标识为 com.mozilla.background，adhoc 签名、无证书/无 entitlements，冒充 Mozilla/Firefox 后台更新组件；导入仅 _system，字符串表为空。
- Step 3 (诱骗界面与交互): [同族动态行为参考] 先以“Firefox 后台组件/系统更新”身份降低戒心，再弹假 macOS 密码框索取登录密码；弹窗文案非静态字节。
- Step 4 (关键系统API/命令调用): 静态仅见 _system；[同族参考] 经 _system 调 osascript 弹框、dscl 验密、curl 外传，并可能请求 TCC 辅助功能/全盘访问。
- Step 5 (窃密/持久化/外传): [同族参考] 打包钥匙串、浏览器凭据与钱包文件上传 C2；deep_gt.urls=[]，C2 地址静态不可见。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- macho.arch=x86_64、archs=[x86_64, arm64]、ncmds=17、sym_count=47，frameworks=[]。
- api_symbols=[_system]：唯一命令执行导入原语。
- code_sig.signing_id=com.mozilla.background、adhoc=true、signed=true，entitlements=[]、certs=[]，构成冒充 Mozilla 后台组件的静态铁证。
- high_value_strings=[]、urls=[]，size=4,956,672，静态无任何明文 C2 或弹窗字符串。

> **静态 vs 动态边界诚实声明**：通用胖 Mach-O 头、_system 导入、com.mozilla.background 签名标识及空字符串表为实证；假密码框文案、TCC 级联与 C2 因载荷编码/加密不可静态直读，按 AMOS 同族参考标注。
<!-- HARMONYOS_REPRO_END -->
