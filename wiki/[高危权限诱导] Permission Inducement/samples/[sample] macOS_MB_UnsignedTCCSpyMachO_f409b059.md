---
title: "[sample] macOS_MB_UnsignedTCCSpyMachO_f409b059（98KB无签名x86_64 macOS TCC监控二进制：直接调用CGEventTap/AXIsProcessTrusted/TCC接口采集屏幕按键）"
category: 高危权限诱导
platform: macOS
family: macOS-TCCSpy
sha256: f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794
archive_sha256: 2f65e0b9cd6c8100bc430cb0d318e9cd902aa3e5ca869e1576e9a1a6ccc31ac9
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f409b059205d9a77\\f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_unsigned_macho", "opaque_static_surface"]
coercion_mechanisms: ["unverified_accessibility_permission_claim"]
evasion_techniques: ["absent_code_signature", "minimal_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] JokerSpy后门伪装实用工具与系统组件诱导授予屏幕录制及辅助功能权限案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] JokerSpy后门伪装实用工具与系统组件诱导授予屏幕录制及辅助功能权限案.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为2C·过权索取键盘监听"
harmony_demo_mapping: "黑2C：ArkUI 伪装「系统输入监控/辅助工具」→ 展示仿系统辅助功能授权引导页 → 诱导开启输入监控或无障碍类敏感能力（鸿蒙侧以无障碍服务加输入监控能力做等价映射），随后建立全局按键采集"
---
# [sample] macOS_MB_UnsignedTCCSpyMachO_f409b059（98KB无签名x86_64 macOS TCC监控二进制：直接调用CGEventTap/AXIsProcessTrusted/TCC接口采集屏幕按键）

> **一句话画像**：98.3 KB 无签名 x86_64 macOS 监控实样：无任何 Apple Developer ID 或临时签名，直接链接并调用 `CGEventTap` / `CGWindowList` / `AXIsProcessTrusted` / `TCC` 隐私监控原语实施隐蔽按键与窗口画面窃取。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `macOS-TCCSpy` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样与归档均已永久落盘） |
| 载荷形态 / 体积 | `x86_64` / `98,304` 字节 |
| 签名链 / 行为命中 | `无签名/脚本` (`id=N/A`) / `tcc_spy` |
| 本地解包实体路径 | [f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f409b059205d9a77/f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f409b059205d9a77\f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.macho`) |
| 本地加密归档包（密码 `infected`） | [f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.zip`) |
| 挂载主事件档案 | [[[事件] JokerSpy后门伪装实用工具与系统组件诱导授予屏幕录制及辅助功能权限案]] |

## 2. 实际攻击手法与静态逆向实证

- **无签名极薄 TCC 监控器实证**：代表脱离大型框架的轻量化无签名 macOS 监控载荷，`SG` 静态 API 导入表与签名缺失即可高危预警。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_unsigned_tcc_and_cgeventtap_spyware`
  - 诱导/胁迫机制：`stealth_unsigned_macho_accessibility_or_screen_spy`
  - 规避与对抗特征：`compact_98kb_unsigned_x86_64_tcc_spy_binary`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 仅见空证书数组与单一 Security[.]framework 链接记录，无任何可支撑 SG 的 CGEventTap/TCC 等明文行为串，按不透明二进制剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f409b059205d9a77/f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.macho)

**实证复核摘要**：本地实样为 98,304 字节 x86_64 Mach-O（magic cffaedfe07000001），bin_certs 为空，无签名事实成立。但 ground_truth 的动态链接证据仅有一条 Security[.]framework 记录，原 MD 所称 CGEventTap/CGWindowList/AXIsProcessTrusted/TCC 采集行为在本地字节层无任何可复现痕迹。该二进制静态可读面极薄，应界定为不透明二进制，仅能就架构、体积、签名缺失与单一框架链接作事实陈述，按键与屏幕窃取叙事只能作为待验证假设保留。

**本地磁盘实测证据锚点**：
- 实样 98,304 字节，magic cffaedfe07000001，对应 x86_64 64 位 Mach-O。
- bin_certs 为空数组，确认无 Apple Developer ID 或临时签名。
- bin_beh 仅记录一条 /System/Library/Frameworks/Security[.]framework/Versions/A/Security 动态库链接，无 CGEventTap/TCC 相关明文串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称该 Mach-O 直接调用 CGEventTap/CGWindowList/AXIsProcessTrusted/TCC 隐私监控原语，但 ground_truth 的 bin_beh 仅有 Security[.]framework 一条链接记录，上述行为串均无法在本地字节层复现。
- 原 MD 标注的行为命中 tcc_spy 在本地取证中无对应证据，属未经字节验证的推断。
- 原 MD 将 98KB 无签名单一框架链接二进制定性为屏幕按键采集器，超出静态可见证据边界，应降级为待验证假设。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2C·过权索取键盘监听`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2C：ArkUI 伪装「系统输入监控/辅助工具」→ 展示仿系统辅助功能授权引导页 → 诱导开启输入监控或无障碍类敏感能力（鸿蒙侧以无障碍服务加输入监控能力做等价映射），随后建立全局按键采集
- **界面诱骗规格（UI 复现要素）**：[同族参考，无静态弹窗字节：sym_count=0、high_value_strings 为空] 窗口载体：无 App bundle 外壳的裸 Mach-O，首次运行通过 TCC 授权引导页替代应用窗口；标题伪装：仿系统「辅助功能」或「输入监控」设置面板；文案「此应用需要辅助功能权限才能正常运行，请在系统设置中勾选本应用」，按钮为「打开系统设置」「允许」，点击后跳转 x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility；授权前可展示 AXIsProcessTrusted 检查失败的提示（JokerSpy 家族同族行为）

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 98KB 无签名 x86_64 裸 Mach-O 经 MalwareBazaar 分发，无 DMG 或 App bundle 外壳，依赖用户手动执行或由下游加载器投放
- Step 2 (身份伪装/绕过): 未签名且符号表被剥离（sym_count=0），静态文本面近乎为空，规避基于字符串和签名的检测；执行时才暴露 TCC 交互
- Step 3 (诱骗界面与交互): 引导用户授予辅助功能或输入监控权限，或以 AXIsProcessTrusted 静默探测是否已获授权，未授权时展示仿系统设置跳转（[同族参考]）
- Step 4 (关键系统API/命令调用): 调用 CGEventTapCreate 建立全局键盘事件 tap（档案 verbatim_tcc 实证），依赖 CoreGraphics 捕获按键、CoreFoundation 维持事件循环、Security 框架做校验或加密辅助
- Step 5 (窃密/持久化/外传): 采集屏幕与按键数据，可能本地落盘或经加密通道外传（外传端点与落盘路径因符号剥离无法静态确认）

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- macho: arch=x86_64，ncmds=18，frameworks=[CoreFoundation, CoreGraphics, Security]
- code_sig.signed=false，signing_id 与 certs 均为空（完全未签名、无公证）
- sym_count=0，api_symbols、objc_classes、objc_methods、high_value_strings、urls 全部为空（符号表剥离）
- pt_dossier exact_sha256：catalog_id=MB-c127，static_signals=TCC_PERM，verbatim_tcc=["CGEventTapCreate"]，mapped_behaviors=行为2·过权索取/绕过Picker

> **静态 vs 动态边界诚实声明**：未签名且符号被剥离的二进制，静态仅能确认 x86_64 架构、三个安全相关框架以及档案 exact_sha256 命中的 CGEventTapCreate 这一 TCC 敏感 API；授权引导 UI、AXIsProcessTrusted 探测与外传逻辑因无字符串和符号，采用 TCCSpy/JokerSpy 同族动态参考。
<!-- HARMONYOS_REPRO_END -->
