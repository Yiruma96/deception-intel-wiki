---
title: "[sample] OSX.ColdRoot 伪装 com.apple.audio.driver 与 LSUIElement 无图标后台隐身延迟索密实测逆向（f8cf1ae8）"
type: sample-analysis
category: 密码框诱导
family: ColdRoot
platform: macOS
sha256: f8cf1ae877bc1b70b35325b5e255a03df789cd09805ad6d394441a8b8e553de3
package: com.apple.audio.driver
app_name: "com.apple.audio.driver"
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
attack_surface: ["macOS_app_bundle_execution", "Apple_system_driver_masquerade", "icon_plist_lure_bundle"]
coercion_mechanisms: ["system_component_masquerade", "custom_icon_disguise"]
evasion_techniques: ["apple_bundle_id_spoofing", "LSUIElement_dockless_stealth", "UPX_packer_artifact"]
solvable_layers: ["HSDR", "3B-Agent", "Out-of-Scope-UI-Boundary"]
tags: [sample-analysis, ColdRoot, macOS, 密码框诱导, 高危权限诱导, 冒充Apple系统包名, LSUIElement隐身, 键盘记录, 辅助功能TCC篡改]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\mac\\\\malware\\\\objective_see\\\\ColdRoot.zip"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_objective_see
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5·侧载包名冒充系统组件（如以系统音频驱动命名）+ 无图标后台驻留，登录或冷启动后延迟弹授权诱导；级联目标为行为2C 键盘监听（等价复现为开发者鉴权或输入监控类权限的过权索取）"
---
# 实测样本逆向剖析：OSX.ColdRoot（`com.apple.audio.driver2.app` / `f8cf1ae8`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[ColdRoot.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/ColdRoot.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ColdRoot.zip`)

> **核心归档结论**：本样本是 Objective-See（Patrick Wardle）经典曝光的 **OSX.ColdRoot 跨平台 RAT macOS 实测真身**（`ColdRoot.zip`，内含 `com.apple.audio.driver2.app`，983 KB 未签名 Mach-O）。ColdRoot 完整示范了桌面端 **「冒充系统核心驱动包名（`com.apple.audio.driver`）+ `LSUIElement=true` 无图标隐身驻留 + 弹出系统密码框提权篡改 TCC.db 获取辅助功能（Accessibility）永久监听权」** 的复合诱导范式：应用伪装成苹果系统音频驱动并以文档图标（`macicon.icns`）诱骗双击，运行后彻底隐藏于 Dock 之外，向受害者弹出伪装为系统组件/驱动授权的密码请求框骗取管理员密码，随即借助提权直接向系统 TCC 数据库写入自身授权记录，实现无感知全局键盘记录、远程桌面截屏与持久化驻留。

---

## 一、样本元数据与苹果系统包名冒充核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `f8cf1ae877bc1b70b35325b5e255a03df789cd09805ad6d394441a8b8e553de3` |
| **家族 / 来源** | ColdRoot（Objective-See macOS Malware Collection 实测档案 `M5-01`） |
| **伪装应用束路径** | `Coldroot/com.apple.audio.driver2.app/Contents/MacOS/com.apple.audio.driver`（983,040 字节，**`signature_status = unsigned`**） |
| **冒充苹果系统 `Info.plist`** | **`CFBundleIdentifier = "com.apple.audio.driver"`**、`CFBundleExecutable = "com.apple.audio.driver"`、`CFBundleName = ""`、`CFBundleDisplayName = ""`、**`LSUIElement = true`** |
| **配套诱饵与配置文件** | `Contents/Resources/macicon.icns`（449 KB 伪装图标）、`Contents/MacOS/conx.wol`（146 字节配置文件） |

---

## 二、从「伪装苹果音频驱动隐身启动」到「索密提权写 TCC」攻击链剖析

| 阶段 | 载体与锚点 | 攻击手法与 UI 层表现 |
| --- | --- | --- |
| **Stage 1：文档图标诱饵 + 冒充 `com.apple.audio.driver` 无签名启动** | `com.apple.audio.driver2.app` + `macicon.icns` + `LSUIElement=true` | 借助伪装文档/系统驱动图标诱骗受害者双击运行；由于 `Info.plist` 将 `CFBundleName` 留空且置 `LSUIElement=true`，进程一经启动即在 Dock 栏与任务切换器中彻底隐身，且进程名直接伪装为苹果系统音频驱动 `com.apple.audio.driver`。 |
| **Stage 2：延迟弹出伪系统驱动授权密码框** | 伪造系统认证窗（宿主实际为未签名 `com.apple.audio.driver`） | 在用户毫无防备时以「系统音频驱动/组件需要管理员权限」为由索取系统开机密码；即使用户审视弹窗中显示的进程/组件名，看到的也是极其逼真的 `com.apple.audio.driver`。 |
| **Stage 3：以骗得口令篡改 TCC 数据库并建立持久化** | 提权写入 `TCC.db`（`kTCCServiceAccessibility`）+ LaunchDaemon 持久化 | 拿到管理员密码后，ColdRoot 绕过手动勾选系统隐私列表的步骤，直接提权为自身授予辅助功能（Accessibility）权限，进而在后台静默捕获全部击键（含密码与隐私输入）、截取桌面并维持远控连接。 |

---

## 三、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（零误报苹果/系统前缀签名硬规则）**：
   - **关键通杀规则**：任何 **`CFBundleIdentifier` 以 `com.apple.*`（或鸿蒙 `com.huawei.*` / `ohos.*`）开头，但二进制体未携带系统官方根证书有效签名（本样本甚至完全 `unsigned`）** 的应用包，100% 属恶意系统组件仿冒，入库即刻判黑！
   - 叠加 `CFBundleName=""` + `LSUIElement=true`（空名隐身），进一步确认无任何合法商业场景。
2. **HSDR 与 page-tagger / 3B Agent（延迟突袭与真实包名溯源）**：
   - 在桌面端（macOS / HarmonyOS PC）UTG 审计中，记录每一帧窗口的 `timestamp_ms`、`window_owner_bundle` 与签名状态：凡 **无主窗口/无托盘图标（`LSUIElement=true`）的未签名三方进程** 静默潜伏后突然弹出索要管理员密码或系统特权的模态对话框，3B Agent 直接判定为高危系统仿冒突袭并强阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent, Out-of-Scope-UI-Boundary` — 主载荷疑似 UPX 加壳且 beh_hits 为空，没有可验证的静态行为字符串，SG 静态层无法依据字节给出可靠判定，故剔除。
- **落盘二进制精确校验**：`SHA-256 = f8cf1ae877bc1b70b35325b5e255a03df789cd09805ad6d394441a8b8e553de3` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//mac//malware//objective_see//ColdRoot.zip)

**实证复核摘要**：零信任复核实证：ZIP 确含一个未签名 Mach-O 应用束，其 Info.plist 将 `CFBundleIdentifier` 与 `CFBundleExecutable` 均伪装为苹果系统音频驱动 `com[.]apple[.]audio[.]driver` 并置 `LSUIElement=true`，可脱离 Dock 隐身驻留，配合 `macicon[.]icns` 与 `readme[.]txt` 构成冒充系统组件的诱骗投递形态，伪装与隐身属性在字节层可确证。主载荷内唯一 URL 为 `hxxp://upx[.]sf[.]net`（UPX 打包器特征串）且 `beh_hits` 为空，原 MD 声称的假系统密码框、TCC.db 篡改、键盘记录与远程截屏均无明文行为字节佐证，只能视作家族先验知识而非本次实测结论。据此该样本保留恶意定性但改归「冒充系统组件的 RAT/加载器」子轨，静态结论严格止于解包元数据边界，不应保留 `ui_fake_password_modal` 口径，SG 静态层不成立。

**本地磁盘实测证据锚点**：
- ZIP 实测解包 6 个成员，主载荷为 `Coldroot/com[.]apple[.]audio[.]driver2[.]app/Contents/MacOS/com[.]apple[.]audio[.]driver`（983,040 字节，SHA-256 `d7cd18d3e6929dd1e5c12613f9a937fd45f75aa6e0ecee70908d2638f6b3ce7c`，magic `cefaedfe` 即 32 位 Mach-O 魔数），certs 为空即未签名。
- 同包 `Info.plist` 实测 `CFBundleIdentifier` 与 `CFBundleExecutable` 均为 `com[.]apple[.]audio[.]driver`，`LSUIElement=true`，并含 `macicon[.]icns` 图标与 `readme[.]txt`，构成冒充苹果系统驱动的无 Dock 图标应用束。
- 主载荷唯一检出 URL 为 `hxxp://upx[.]sf[.]net`（UPX 打包器特征串），`beh_hits` 为空，没有假密码框、键盘记录或 C2 等可读行为证据。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 断言「弹出系统密码框骗取管理员密码」「篡改 TCC.db 授予辅助功能」「全局键盘记录与远程桌面截屏」，但 ground_truth 的 beh_hits 为空，也没有检出任何 osascript、对话框、TCC 或键盘记录类行为字符串；载荷疑似 UPX 加壳，上述行为在字节层完全无法验证。
- 原 MD 所称「伪装文档图标」，仅能验证应用束内存在 `macicon[.]icns` 资源文件，而 ground_truth 未解析其图像内容，因此无法确认图标为文档样式。
- 原 MD 以「实测深度逆向」定性跨平台 RAT 的完整能力，而本地取证仅覆盖 ZIP 成员清单、Info.plist 文本、Mach-O 头与 UPX 特征串等元数据级事实，断言深度超出取证边界。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5·侧载包名冒充系统组件（如以系统音频驱动命名）+ 无图标后台驻留，登录或冷启动后延迟弹授权诱导；级联目标为行为2C 键盘监听（等价复现为开发者鉴权或输入监控类权限的过权索取）
- **界面诱骗规格（UI 复现要素）**：【窗口载体】com.apple.audio.driver2.app 后台 App（LSUIElement=true）：无 Dock 图标、无菜单栏，静默驻留 [实测 zip_plists]。【标题/图标伪装】Bundle ID 与可执行文件均命名为 com.apple.audio.driver（苹果系统音频驱动命名），配 Resources/macicon.icns 与 PkgInfo，冒充 Apple 系统组件 [实测 zip_members/plist]。【弹窗设计】运行后延迟或冷启动触发，冒充系统音频驱动安装或授权提示索取管理员口令 [同族动态参考，objective-see blog_0x2A]；逐字文案因 UPX 加壳（sym_count=0、无字符串）无法静态读出 [静态边界]。复现建议：系统风格驱动图标，弹窗标题为「Apple 音频驱动组件需要更新」，配系统样式密码输入框与「好 / 取消」按钮，延时 5–30 秒出现 [设计建议，非静态实测]。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1（投递与入口）：ColdRoot.zip 解压得到 Coldroot/ 目录（readme.txt 与 com.apple.audio.driver2.app），以「音频驱动安装包」形式诱导用户手动运行；主二进制为 UPX 加壳的 i386 Mach-O。
- Step 2（身份伪装/绕过）：二进制 Bundle ID、可执行名与图标全部伪装成 com.apple.audio.driver（Apple 音频驱动）；Mach-O 未签名（signed=false）[实测]；LSUIElement=true 无图标隐身，避免用户发现 [实测]。
- Step 3（诱骗界面与交互）：后台驻留后延迟弹假系统授权或密码提示，以安装、更新音频驱动组件为名索取管理员凭据 [同族动态参考]。
- Step 4（关键系统 API/命令调用）：预期链路为提权后安装 LaunchAgent/LaunchDaemon 持久化、注册键盘事件监听、篡改或守护辅助功能 TCC 授权以防撤销 [同族动态参考；UPX 剥离符号表，无法静态直证]。
- Step 5（窃密/持久化/外传）：键盘记录与主机信息长期外传；静态字符串仅剩 UPX 壳标记 hxxp://upx[.]sf[.]net，C2 完全不可见 [静态边界]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- zip 内 Info.plist：CFBundleIdentifier=com.apple.audio.driver、CFBundleExecutable=com.apple.audio.driver、LSUIElement=true（冒充苹果音频驱动 + 无图标隐身）
- Mach-O：arch=i386、runtimes=[UPX_PACKED]、sym_count=0、signed=false（无证书、无 Entitlements），字符串仅含 UPX 壳标记 hxxp://upx[.]sf[.]net
- zip 成员：Coldroot/readme.txt、com.apple.audio.driver2.app/Contents/MacOS/{com.apple.audio.driver, conx.wol}、Resources/macicon.icns、PkgInfo
- pt_dossier：sample_id=M5-01、behavior_code=行为5·冒充系统身份与后台隐身延迟突袭、match_type=exact_sha256、writeup=objective-see blog_0x2A

> **静态 vs 动态边界诚实声明**：包名与可执行名冒充 com.apple.audio.driver、LSUIElement 隐身、UPX 加壳均由 plist 与字节直接证实；但 UPX 剥离后无任何 API 符号与明文弹窗文案，键盘监听、持久化与 TCC 防撤权链路全部来自 objective-see 对 ColdRoot 的动态分析，已逐条标注 [同族动态行为参考]，不作为该二进制的静态直出结论。
<!-- HARMONYOS_REPRO_END -->
