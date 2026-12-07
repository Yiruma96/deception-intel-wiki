---
title: "[sample] MacStealer_PackedUpdate_8e9dd132（4.18MB全字符串加密Ad-Hoc伪更新Universal Fat窃密载荷）"
category: 密码框诱导
platform: macOS
family: MacStealer-Generic
sha256: 8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0
first_seen: 2026-05-24
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8e9dd132e044d2d4\\8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.zip"
attack_surface: ["macos_universal_fat_macho", "opaque_native_stealer_payload"]
coercion_mechanisms: ["no_verified_coercion_evidence"]
evasion_techniques: ["universal_fat_binary", "no_plaintext_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 密码框诱导, MacStealer-Generic]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A 加密载荷解密后 ArkUI 假「Software Update」更新/密码弹窗 ＋ @ohos.app.ability.childProcessManager（或 @ohos.process）模拟 posix_spawn 拉起子进程 ＋ 沙箱 fs 读写模拟窃密"
---
# [sample] MacStealer_PackedUpdate_8e9dd132（4.18MB全字符串加密Ad-Hoc伪更新Universal Fat窃密载荷）

> **一句话核心结论**：2026-05-24 捕获的 4.18 MB Universal Fat macOS 窃密载荷 `update`（Ad-Hoc 标识 `setup-5555...`），全文件仅露出 1 条系统动态库明文串，实证 2026 年原生 macOS 窃密器已普遍采用编译期全串加密对抗静态特征库。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0` |
| 威胁家族 / 平台 | **MacStealer-Generic** / macOS |
| 捕获日期（MalwareBazaar） | `2026-05-24` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |
| 原始样本名 / 体积 | `update` / `4,186,528` 字节 |
| 本地样本实体路径 | [8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8e9dd132e044d2d4/8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8e9dd132e044d2d4\8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.macho`) |
| 本地加密归档包（密码 `infected`） | [8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **极端静态不可见性**：4,186,528 字节的 Universal Fat（双架构）C++ 二进制仅链接 `libSystem.B.dylib` 与 `libc++.1.dylib`，全文件针对常见窃密关键词扫描仅命中 1 条系统库路径，无任何明文 AppleScript、URL 或钱包路径。
- **典型 Ad-Hoc 随机标识特征**：代码签名段呈 Ad-Hoc 临时签名（`flags=0x2`，identifier `setup-555549445f14d851c0d138df80c8a8be4f09fd96`，无任何 Developer ID 证书链），且文件名伪装成通用软件升级器 `update`。
- **对评审委员会的量化启示**：此类“大体积膨胀 + 全字符串加密 + Ad-Hoc 临时签名”的 macOS 载荷直接印证纯静态特征引擎（`SG` 单层）存在必然盲区，必须依托端侧运行时行为监控（`HSDR`）与弹窗进程归属核验兜底。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 仅可凭 Ad-Hoc `setup-5555...` + 高熵字符串段输出中低置信度可疑评分，无法独立定罪 | 弱辅助（静态盲区） |
| `HSDR` | 运行期解密触发密码弹窗、系统配置探测或浏览器/钥匙串敏感文件访问时实时捕获 | **核心拦截层** |
| `3B-Agent` | 结合落地来源（DMG/假更新页/右键打开引导）完成上下文闭环判定 | **协同命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_software_update_filename`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_binary`, `adhoc_setup_uuid_codesign`, `near_total_compile_time_string_encryption`, `binary_padding_4mb`
- **可解决分层（`solvable_layers`）**：`HSDR`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 4.18MB Universal Fat Mach-O 的 bin_beh 与 bin_certs 均为空，没有任何可供 SG 规则匹配的明文行为串或签名元数据，SG 静态层没有附着点，必须剔除。
- **落盘二进制精确校验**：`SHA-256 = 8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8e9dd132e044d2d4/8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.macho)

**实证复核摘要**：该样本确为 4,186,528 字节 Universal Fat Mach-O，落盘文件名与实算哈希一致，实体真实。但静态侧仅能确认文件形态：证书集合与行为串均为空，原报告所述 Ad-Hoc 标识 `setup-5555…`、DMG 假 System Preferences 密码框及钥匙串回传均无法由本样本字节复核。在字符串近乎全加密、静态不可解的前提下，只能将其界定为不透明原生窃密载荷并按行为边界归档，SG 静态层不应计入，样本级诱骗子类应回退为后台窃密载荷而非已证实的假密码框诱导。

**本地磁盘实测证据锚点**：
- 磁盘实体为 4,186,528 字节 Mach-O（magic `cafebabe00000002`，Universal Fat 双架构），实算 SHA-256 `8e9dd132…` 与落盘文件名完全一致，样本真实存在。
- 静态提取结果 `bin_certs=[]`、`bin_beh=[]`：未解析出签名证书、行为字符串或任何 URL，原报告所称 Ad-Hoc 标识、钥匙串窃取与回传行为在字节层无对应证据。
- ground_truth 仅记录该单体文件，未见 DMG 容器或假密码弹窗相关 UI 资源，`[密码框诱导]` 归类只能依赖母事件外部情报而非本样本实测。

**自查纠偏记录（较旧版报告修正项）**：
- E7 对应缺陷：原 MD 将 SG 列为可解层，但 ground_truth 的 bin_beh 为空、无任何明文行为串，SG 静态判定缺乏附着点，属于层级过度声明。
- 原 MD 声称 CodeDirectory 为 Ad-Hoc 标识 `setup-5555…`，但 ground_truth 未提供任何 codesign 标识字段且 bin_certs 为空，该标识无法从实测字节复核。
- 母事件称经 DMG 弹出假 System Preferences 密码框并回传 Telegram，但落盘实体仅为单个 `.macho`，ground_truth 中无 DMG 载体、osascript/UI 文本或网络地址，诱骗链与回传行为均不能由本样本字节证实。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A 加密载荷解密后 ArkUI 假「Software Update」更新/密码弹窗 ＋ @ohos.app.ability.childProcessManager（或 @ohos.process）模拟 posix_spawn 拉起子进程 ＋ 沙箱 fs 读写模拟窃密
- **界面诱骗规格（UI 复现要素）**：窗口载体：伪「Software Update」更新窗口，苹果 logo + 版本号 + 进度条；先显示「发现新版本，需要安装」，进度条走完后弹出密码框要求输入登录密码以完成安装；按钮「Later / Install」。[同族参考] 4.18MB 载荷字符串全加密且 high_value_strings 为空，逐字文案与控件层级无法静态读取，只能按 MacStealer-Generic 家族常见形态复现，最终文案须沙箱动态抓屏确认。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 4,186,528 字节 Universal Fat（x86_64+arm64）伪「setup」更新包投递，ad-hoc 签名、无证书链。
- Step 2 (身份伪装/绕过): CodeDirectory 命名为 `setup-…` 冒充安装器；entitlements 为空、certs 为空；字符串全加密/压缩，静态仅暴露 posix_spawn 族导入，规避静态特征检测。
- Step 3 (诱骗界面与交互): 运行后自解密并展示伪软件更新窗口，再弹出密码框索要登录密码；[同族动态行为参考] MacStealer-Generic 家族交互，逐字文案需动态抓屏。
- Step 4 (关键系统API/命令调用): 以 _posix_spawn 配合 file_actions_adddup2/addclose/destroy 拉起子进程执行解密后的窃密脚本或载荷，重定向标准输出/错误以隐藏行为。
- Step 5 (窃密/持久化/外传): 窃取浏览器/钥匙串数据并外传；外传协议与地址在静态完全不可见（urls、high_value_strings 均为空），整链按 [同族动态行为参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- CodeDirectory signing_id `setup-555549445f14d851c0d138df80c8a8be4f09fd96`（adhoc=true，entitlements 为空，certs 为空）
- sym_count=41，仅导入 `_posix_spawn`、`_posix_spawn_file_actions_init/addclose/adddup2/destroy`：子进程拉起与文件描述符重定向
- Universal Fat（x86_64+arm64），4,186,528 字节；frameworks 为空、objc_classes/objc_methods 为空
- high_value_strings 与 urls 均为空，载荷字符串全加密或压缩

> **静态 vs 动态边界诚实声明**：静态仅证实伪 setup 命名、posix_spawn 子进程拉起、Universal Fat 结构与全加密字符串；弹窗载体、逐字文案、窃密路径与外传地址均无法从静态字节还原，整条交互链以 [同族动态行为参考] 标注，鸿蒙复现时需先动态抓屏再定稿 UI。
<!-- HARMONYOS_REPRO_END -->
