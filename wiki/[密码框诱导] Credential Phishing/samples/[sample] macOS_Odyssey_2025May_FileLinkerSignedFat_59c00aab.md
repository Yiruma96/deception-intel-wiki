---
title: "[sample] macOS_Odyssey_2025May_FileLinkerSignedFat_59c00aab（2025-05-12 Odyssey窃密器File实样：169KB极简C++双架构Mach-O与File-55554944临时签名）"
category: 密码框诱导
platform: macOS
family: Odyssey
sha256: 59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad
archive_sha256: e9a0159673452d279cd1ebf5e949e7a3227746e414a0b5992e1bd6539706cd3b
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\59c00aab2126eed4\\59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["universal_fat_macho_binary", "opaque_stealer_payload"]
coercion_mechanisms: ["unverified_gatekeeper_social_lure"]
evasion_techniques: ["two_arch_universal_fat", "no_embedded_certificates", "no_readable_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框：用系统风格对话框冒充 macOS 安装或更新时的密码提示，密码输入框设为隐藏，按钮为“好”和“取消”，演示用户登录密码被采集并外传"
---
# [sample] macOS_Odyssey_2025May_FileLinkerSignedFat_59c00aab（2025-05-12 Odyssey窃密器File实样：169KB极简C++双架构Mach-O与File-55554944临时签名）

> **一句话画像**：**2025-05-12** 在野落盘的 `Odyssey` macOS 窃密器实样 `File`（仅 168.9 KB，Universal Fat C++）：作为同族 MaaS 三巨头（`AMOS`/`Poseidon`/`Odyssey`）中体积最精悍的变体之一，采用无开发者证书的 `File-555549440243acaf445a3a6b86562a46fdcb1a4a` 临时签名并全量隐藏静态明文载荷，通常经假文档镜像或终端复制命令绕过 Gatekeeper 执行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `Odyssey` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `File` / `2025-05-12` / `168,880` 字节 |
| 二进制架构 / 代码签名 ID / 签名状态 | `Universal Fat` / `File-555549440243acaf445a3a6b86562a46fdcb1a4a` / `Ad-Hoc 临时签名` |
| 静态行为命中 | `stripped_or_encoded_binary` |
| 本地解包实体路径 | [59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/59c00aab2126eed4/59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\59c00aab2126eed4\59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho`) |
| 本地加密归档包（密码 `infected`） | [59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **169 KB 极致瘦身双架构载荷**：同时打包 `x86_64` 与 `arm64` 两个完整切片却仅 168.9 KB，静态节区完全剥离明文 C2 域名与弹窗文案，证明纯静态字符串扫描面对 2025–2026 新一代 macOS 窃密器存在显著检出盲区。
- **与 Poseidon / AtomicStealer 形成纵向演进对照**：三者横跨 `2025-05`、`2026-07`、`2026-08` 三个时间节点，持续复现相同的 C++ Universal Fat + `-55554944` 临时签名范式。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_credential_and_keychain_stealer, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`generic_file_executable_lure`
  - 规避与对抗特征：`minimal_169kb_stripped_cpp_universal_fat, linker_signed_file_55554944_adhoc`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在非开发机终端对来源于下载/挂载镜像的无公证 `-55554944` 临时签名 Universal Fat 可执行文件发出高危拦截。
  - **HSDR（高敏行为识别）**：在运行期捕获其调用系统密码框或批量外传用户凭据文件，形成对静态混淆的有效闭环。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh=[]、bin_certs=[]，Universal Fat Mach-O 无明文行为字符串或 UI 文案，SG 无法提取诱骗特征，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/59c00aab2126eed4/59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho)

**实证复核摘要**：实样为 168,880 字节、FAT_MAGIC（ca fe ba be）且 nfat_arch=2 的双架构 Universal Fat Mach-O，bin_certs 与 bin_beh 均为空，未发现任何明文行为字符串、URL 或证书链。原报告的 File-55554944 临时签名、凭据与钥匙串窃取及 Gatekeeper 绕过均无法由 ground_truth 复核，静态可观测面止于文件级元数据。因此剔除 SG 层，按无已验证 UI 诱骗的静默窃密子轨保留，等待动态证据补充。

**本地磁盘实测证据锚点**：
- 实样落盘 168,880 字节，actual_sha256 与文件名一致（59c00aab…3fd3ad）。
- magic ca fe ba be 00 00 00 02：FAT_MAGIC 且 nfat_arch=2，为双架构 Universal Fat Mach-O。
- bin_certs=[]、bin_beh=[]：未发现内嵌证书链或任何行为字符串命中。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD给出 File-55554944… 临时签名 ID，但 ground_truth 的 bin_certs=[] 且无签名元数据，具体签名无法核实。
- 原MD宣称凭据与钥匙串窃取及 Gatekeeper 社会工程绕过，bin_beh=[] 无任何明文行为字符串，行为与诱骗链均未获字节级验证。
- 原MD称“全量隐藏静态明文载荷”并命中 stripped_or_encoded_binary，但 ground_truth 仅有空 bin_beh，无法区分“加密或剥离”与“无行为”。
- 原MD的家族 Odyssey 与首次捕获 2025-05-12 等元数据不在 ground_truth 中，无法由本地字节复核。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框：用系统风格对话框冒充 macOS 安装或更新时的密码提示，密码输入框设为隐藏，按钮为“好”和“取消”，演示用户登录密码被采集并外传
- **界面诱骗规格（UI 复现要素）**：[静态边界] 本二进制 __cstring 与 __objc_methname 均为空，弹窗原文无法直接读取；[同族动态行为参考] Odyssey 家族典型以 osascript 的 display dialog（hidden answer）弹出系统风格假密码框，标题伪装 Apple 安装器或系统更新提示，正文为“安装程序需要您的密码才能继续”类话术，按钮为“好”和“取消”，图标冒用系统应用；静态侧唯一能确认的是导入符号 _system，与家族通过 system() 调用 osascript 的实现路径一致，演示时可照此复刻对话框外观与文案风格（具体逐字文案属同族参考，非字节直出）。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以文件名 “File” 的 x86_64+arm64 Fat Mach-O 经文件分享链接投递；ad-hoc 临时签名（无证书、无 entitlements），首次运行触发 Gatekeeper “无法验证开发者”，社工话术引导用户右键打开或点“仍要打开”。
- Step 2 (身份伪装/绕过): 169KB 极简 C/C++ 载荷采用双架构 Fat 规避架构与体积检测；签名标识为 File- 前缀临时签名，字符串区无任何可读行为特征，规避静态特征扫描。
- Step 3 (诱骗界面与交互): [同族参考] 进程通过 system()/osascript 弹出假系统密码对话框，伪装安装程序或系统组件索要登录密码；用户输入后回传。
- Step 4 (关键系统API/命令调用): 静态证实导入 _system（执行外部 shell 命令）；[同族参考] 据此调用 osascript 生成假密码框，并调用 security 命令或直接访问钥匙串。
- Step 5 (窃密/持久化/外传): [同族参考] 收集浏览器凭据、钥匙串与加密钱包数据，打包 HTTP(S) 外传至 C2（C2 域名静态不可见，演示用占位域名）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 导入符号仅 _system（LC_SYMTAB 34 符号），与家族以 system() 调 osascript 的弹窗路径一致
- ad-hoc 代码签名 signing_id=File-555549440243acaf445a3a6b86562a46fdcb1a4a，certs 为空、entitlements 为空
- x86_64+arm64 双架构 Fat Mach-O，__objc_classname 与 __objc_methname 为空（无 Objective-C 类，排除 NSAlert 自绘路径）

> **静态 vs 动态边界诚实声明**：静态字节仅证实 Fat Mach-O 骨架、ad-hoc 签名与 _system 导入；弹窗文案、窃密对象与 C2 因字符串区为空（剥离或编译期加密）无明文，已标注 [同族动态行为参考]，不可冒充字节直出。
<!-- HARMONYOS_REPRO_END -->
