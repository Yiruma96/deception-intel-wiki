---
title: "[sample] macOS_FakeFinderApp_2026Oct_UniversalTarGz_9695e8fd（2026-10-27 仿冒访达Finder.app双架构归档实样sample.tar.gz：1.26MB跨架构伪装系统核心文件管理器）"
category: 高危权限诱导
platform: macOS
family: FakeFinder-macOS
sha256: 9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f
archive_sha256: a0ed3f0a9d8de68dc526a95bafb89b37d9577214ec122b27c6c1a299a4108dff
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9695e8fdcbdc1b30\\9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f.gz"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["gzip_archive_delivery"]
coercion_mechanisms: ["system_app_impersonation_unverified"]
evasion_techniques: ["non_dmg_gzip_archive_delivery"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5：侧载包名/图标冒充系统组件——鸿蒙 PC 上以侧载 HAP 冒用系统文件管理器/访达的名称与图标（如『文件管理』『Finder』），安装后延迟启动或随用户习惯性点击突袭，模拟 macOS 仿冒 Finder.app 的系统马甲手法"
---
# [sample] macOS_FakeFinderApp_2026Oct_UniversalTarGz_9695e8fd（2026-10-27 仿冒访达Finder.app双架构归档实样sample.tar.gz：1.26MB跨架构伪装系统核心文件管理器）

> **一句话画像**：**2026-10-27** 捕获的仿冒 macOS 核心文件管理器 **`Finder.app`** 双架构归档实样 `sample.tar.gz`（1.26 MB，`tags=['Finder.app','gz','macOS','Universal']`）：避开最受关注的 `.dmg` 格式改用 `.tar.gz` 压缩投递伪造的 Universal 架构 `Finder.app`，试图在应用列表、Dock 与系统授权弹窗中混充苹果原生访达进程获取高敏 TCC 权限。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/Archive` / `FakeFinder-macOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `sample.tar.gz` / `2026-10-27` / `1,260,617` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `Finder.app, gz, macOS, Universal` |
| 本地解包实体路径 | [9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f.gz](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9695e8fdcbdc1b30/9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f.gz) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9695e8fdcbdc1b30\9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f.gz`) |
| 本地加密归档包（密码 `infected`） | [9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f.zip`) |
| 挂载主事件档案 | [[[事件] CVE-2021-30657无Mach-O纯脚本应用捆绑包伪装访达文档图标诱导双击零告警击穿Gatekeeper与公证案]] |

## 2. 实际攻击手法与静态逆向实证

- **仿冒苹果最核心系统应用 `Finder.app` + `.tar.gz` 载体切换**：真实 `Finder.app` 仅驻留于受 SIP 保护的 `/System/Library/CoreServices/Finder.app` 且由 Apple 原生系统签名，任何出现在用户下载目录或 `.tar.gz` 内的 `Finder.app` 均为 100% 确定性恶意伪装。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_system_finder_app_impersonation, macos_targz_archive_delivery`
  - 诱导/胁迫机制：`macos_finder_app_system_icon_and_name_spoof`
  - 规避与对抗特征：`tar_gz_container_bypasses_dmg_focused_rules, universal_binary_fake_finder_app_oct2026`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：建立 macOS SIP 核心系统应用路径强绑定规则（`Finder.app`/`System Settings.app`/`Safari.app` 凡脱离 `/System/` 路径或缺少 Apple 系统签名即秒级阻断）。
  - **HSDR（高敏行为识别）**：拦截解压自 `.tar.gz` 的伪 `Finder.app` 申请完全磁盘访问或监听用户目录。
  - **3B-Agent**：在 TCC 授权界面揭穿非系统路径伪 `Finder` 进程身份。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 本地取证仅到 gzip 容器头（1f 8b 08 00），未解包出 tar 条目、Info.plist、Mach-O 头或脚本明文，SG 静态特征层无任何可复核字节，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9695e8fdcbdc1b30/9695e8fdcbdc1b308d7f47d223144c706dfdf69186d617168f497f8fec11bf8f.gz)

**实证复核摘要**：本地取证仅确认一枚 1,260,617 字节的 gzip 压缩流（magic 1f 8b 08 00）存在，且实际 SHA-256 与文件名哈希一致；解包后的目录结构、可执行体、Info.plist 与代码签名信息均未在取证 JSON 中呈现。原始报告所称的双架构伪 Finder.app、无签名未公证、tar.gz 投递形态、2026-10-27 捕获时间及 CVE-2021-30657 关联，均无法由本地字节复核，属于单一来源情报转述。因此本轮将静态能力限定在容器元数据层，不背书 SG 特征可解性，仅保留 HSDR 与 3B-Agent 的行为侧检测口径。后续需补充解包清单与二级文件解析，方可升级为字节级验证。

**本地磁盘实测证据锚点**：
- 本地磁盘存在 9695e8fd…bf8f.gz，大小 1,260,617 字节，实际 SHA-256 与文件名哈希完全一致。
- 文件头为 1f 8b 08 00，符合 gzip/deflate 压缩流格式，证实当前可见面为压缩容器而非可执行体。
- 取证 JSON 未包含解包清单、二级文件哈希、代码签名或字符串派生，静态可见面止于容器元数据。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 archive_sha256=a0ed3f0a…，但 ground_truth 未提供该哈希，也无 zip 解包校验记录，该值无法复核。
- MD 断言 Universal 双架构、Script/Archive 形态、无代码签名未公证与 2026-10-27 捕获时间；本地取证仅有 gzip 容器头与文件大小，且 ext 仅记为 gz，连内部是否为 tar 归档都无法确认，上述断言均无字节依据。
- MD 将 parent_event 挂接至 CVE-2021-30657（无 Mach-O 纯脚本应用捆绑包绕过 Gatekeeper），样本与该漏洞的关联没有任何解包证据支撑，属推测性情报链接。
- MD 的 solvable_layers 含 SG，但取证 JSON 未解包出任何二级文件或字符串，SG 静态特征层在本轮无可核验字节，应予剔除。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5：侧载包名/图标冒充系统组件——鸿蒙 PC 上以侧载 HAP 冒用系统文件管理器/访达的名称与图标（如『文件管理』『Finder』），安装后延迟启动或随用户习惯性点击突袭，模拟 macOS 仿冒 Finder.app 的系统马甲手法
- **界面诱骗规格（UI 复现要素）**：[档案/元数据，无静态字节] 载体应为解压后的双架构 Mach-O App（归档内主载荷 sample.bin，1,260,617 字节，原始卷预期含 Finder.app 目录结构），图标/名称冒用访达『笑脸』与『Finder』字样；本次 deep_gt 未产出任何 Info.plist、字符串或签名元数据，逐字文案无法静态还原。[同族参考/待动态验证] 建议复现时采用『访达需要更新/访达未正确退出，点击修复』类系统口吻，并在动态沙箱中核对真实提示文案后再定稿。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): tar.gz 归档（成员 `._sample.bin` + `sample.bin`，样本 1,260,617 字节），以『Finder 系统组件更新/修复』类由头投放，刻意避开 DMG/PKG 这类高警戒载体。
- Step 2 (身份伪装/绕过): 载荷名与家族标签指向 Finder.app 仿冒（系统核心文件管理器）；AppleDouble `._sample.bin` 承载扩展属性/资源派生，便于维持 bundle 外观与图标；deep_gt 中 macho=null，无签名、无公证、无 Entitlements 可查。
- Step 3 (诱骗界面与交互): 用户双击后以为在打开或修复访达本身——[同族参考] 一般配系统样式的报错/更新提示或直接静默启动；本样本无任何静态文案可还原，须动态截图确认。
- Step 4 (关键系统API/命令调用): [无静态证据] 预期为 NSWorkspace/open 拉起与 LaunchAgent 常驻，但 deep_gt 未解析出任何符号表，需动态跟踪进程与文件落地。
- Step 5 (窃密/持久化/外传): [无静态证据/同族参考] 系统马甲类载荷通常延迟启动、冒充系统进程驻留并规避用户排查，具体窃密与外传行为须沙箱动态确认后方可写入 Benchmark 脚本。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- tar_members = ["._sample.bin", "sample.bin"]（AppleDouble 元数据 + 单主载荷的极简归档结构）
- 尺寸 1,260,617 字节；macho=null、dmg=null、xar_pkg=null、decrypted=[]、text_preview="" —— 解包管线未产出任何 Mach-O/plist/签名/解密证据
- deep_gt 字段 family=FakeFinder-macOS，配合 MD 记录的 attack_surface=gzip_archive_delivery（非 DMG/PKG 投递面）

> **静态 vs 动态边界诚实声明**：除 tar 成员结构与文件尺寸外全部字段为空（无 Mach-O 解析、无 Info.plist、无解密结果、无 pt_dossier），Finder 冒充与后续行为均由家族标签 + 归档形态推断，属纯黑盒；同事在鸿蒙 PC 复现前必须先过动态沙箱，不可将推断当作字节实证。
<!-- HARMONYOS_REPRO_END -->
