---
title: "[sample] macOS_SignedPKG_AllyDavidson_DeveloperIDInstaller_302ad164（有效Apple开发者证书签发恶意PKG实样：Developer ID Installer: Ally Davidson 4DU8QDZ7J7零警告绕过Gatekeeper）"
category: 高危权限诱导
platform: macOS
family: Signed-PKG-Dropper
sha256: 302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567
archive_sha256: 1b570e610407b738f9ab085ee5f35a50e6c2bc8e98a366137bb4155a3b2c0835
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\302ad1644228fadb\\302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.unknown"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_pkg_xar_container", "native_installer_admin_authorization"]
coercion_mechanisms: ["native_installer_admin_password_prompt"]
evasion_techniques: ["xar_container_nested_payload", "minimal_25_8kb_footprint"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 攻击者将恶意MDM注册mobileconfig封装进PKG诱导macOS管理员授权纳管并信任私有CA签发任意载荷案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 攻击者将恶意MDM注册mobileconfig封装进PKG诱导macOS管理员授权纳管并信任私有CA签发任意载荷案.md"
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "黑·可信签名安装包提权：鸿蒙 PC 模拟合法开发者证书签名的安装包零警告通过校验 → 原生安装向导欢迎页 → 管理员授权 → 双层嵌套 Payload 以高权限落盘；可延伸演示 PKG 内封装 mobileconfig/MDM 纳管并信任私有 CA（档案关联参考）。"
---
# [sample] macOS_SignedPKG_AllyDavidson_DeveloperIDInstaller_302ad164（有效Apple开发者证书签发恶意PKG实样：Developer ID Installer: Ally Davidson 4DU8QDZ7J7零警告绕过Gatekeeper）

> **一句话画像**：持有有效 Apple 安装包开发者证书 **`Developer ID Installer: Ally Davidson (4DU8QDZ7J7)`** 的极简恶意 `.pkg`（XAR）实样（仅 25.9 KB）：凭借合法开发者签名直接零警告通过 macOS Gatekeeper 校验，诱骗目标在原生系统安装器内输入管理员密码，随即借 `preinstall`/`postinstall` 钩子以 `root` 权限执行隐蔽脚本或拉取二阶段载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/PKG` / `Signed-PKG-Dropper` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.unknown` / `PKG/XAR` / `25,860` 字节 |
| 代码签名链 / CodeSign ID | `Developer ID Installer: Ally Davidson (4DU8QDZ7J7)` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.unknown](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/302ad1644228fadb/302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.unknown) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\302ad1644228fadb\302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.unknown`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.zip`) |
| 挂载主事件档案 | [[[事件] 攻击者将恶意MDM注册mobileconfig封装进PKG诱导macOS管理员授权纳管并信任私有CA签发任意载荷案]] |

## 2. 实际攻击手法与静态逆向实证

- **“超轻量 25 KB + 合法 Developer ID Installer”典型恶意 PKG 画像**：正常桌面软件 `.pkg` 通常携带数兆至数十兆应用主体，而仅 25.9 KB 的 XAR 包几乎不含正常应用负载，典型为纯 `preinstall`/`postinstall` 脚本触发器，却借真实个人开发者签名（`4DU8QDZ7J7`）绕过系统拦截。
- **强化白签名对抗实证**：与本库 `RustyAttr`（`4JD8PRGDX9`）、`Yort`（`9272GLLGN6`）等 15+ 枚有效 Apple 证书实样共同向评审委员会证明：绝不可把“Apple 开发者签名有效”等同于安全放行。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_signed_xar_pkg_installer, macos_postinstall_script_execution`
  - 诱导/胁迫机制：`legitimate_macos_installer_admin_prompt_abuse`
  - 规避与对抗特征：`valid_apple_developer_id_installer_4DU8QDZ7J7, compact_25_8kb_script_only_xar_pkg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对体积异常精简（`< 100 KB`）却含可执行 `preinstall`/`postinstall` 脚本、且由低信誉个人 `Developer ID Installer` 签发的 `.pkg` 实施深度脚本解包审计。
  - **HSDR（高敏行为识别）**：实时监控 `installer` 进程在安装脚本中调用 `curl`/`osascript`/`profiles` 或拉起外部下载链接。
  - **3B-Agent**：结合来源网页/邮件与安装包体积异常在管理员密码框前发出提示。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — XAR 是明文归档容器（magic 0x78617221 已由本地实测确认），其中的 PackageInfo、安装脚本与载荷条目原则上可以解包后做静态审阅，因此 SG 层可以求解；但 ground_truth 本批并未提供任何解包产物，SG 结论仍需补充取证。
- **落盘二进制精确校验**：`SHA-256 = 302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/302ad1644228fadb/302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.unknown)

**实证复核摘要**：本地实样确为 25,860 字节的 XAR 容器（magic 0x78617221），其 SHA-256 与报告一致，因此平台判定 macOS/PKG 成立。但 ground_truth 未提供 xar 目录枚举、codesign 签名输出或 preinstall/postinstall 脚本实体，报告中「有效 Apple 开发者证书」「零警告绕过 Gatekeeper」「root 权限拉取二阶段载荷」等关键论断均无本地字节支撑，只能视为对原报告的沿用而非已实证事实。该样本为明文 XAR，静态层本应可解包审阅，当前仅完成容器元数据级核查。建议补齐 `xar -tf`、`codesign -dvvv` 与脚本落盘后，再判定恶意性、家族归属与事件关联。

**本地磁盘实测证据锚点**：
- 本地实样存在，实测 SHA-256 为 302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567，与报告一致，大小 25,860 字节。
- 文件头字节 `78617221 001c0001` 即 ASCII "xar!"（头部 28 字节、版本 1），可确认这是一个 XAR 格式的 macOS 安装包容器。
- 落盘文件名保留 `.unknown` 扩展名；ground_truth 未含 xar 目录、签名或脚本内容，静态可解但当前证据仅达容器元数据级。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 只提供 magic `78617221001c0001` 与大小 25,860 字节，既没有 xar 目录枚举，也没有 codesign 输出和解包产物；报告的标题与画像中称 "Developer ID Installer: Ally Davidson (4DU8QDZ7J7)"，该证书主体与 Team ID 无法通过本地字节核验。
- 报告声称存在 `preinstall`/`postinstall` 脚本的 root 权限执行，并会拉取二阶段载荷，但 ground_truth 中没有任何脚本或载荷实体，这些说法属于未经证实的推断。
- ground_truth 只覆盖解包后的 `.unknown` 文件，不含原始 zip 归档，因此报告中的 `archive_sha256`（1b570e61…0835）无法核验；落盘扩展名仍为 `unknown`，而不是 `pkg`。
- parent_event 指向「恶意 MDM 注册 mobileconfig 封装进 PKG」事件，但 ground_truth 中不存在 mobileconfig 实体，事件归属与家族命名（Signed-PKG-Dropper）均待验证。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：黑·可信签名安装包提权：鸿蒙 PC 模拟合法开发者证书签名的安装包零警告通过校验 → 原生安装向导欢迎页 → 管理员授权 → 双层嵌套 Payload 以高权限落盘；可延伸演示 PKG 内封装 mobileconfig/MDM 纳管并信任私有 CA（档案关联参考）。
- **界面诱骗规格（UI 复现要素）**：窗口载体：macOS 原生 Installer 安装向导（[实测] XAR 内含 Distribution/welcome.html/Resources，标准 Installer 资源结构）。名称/图标：FPMPlayer（[实测] TOC 文件名 FPMPlayer.pkg，疑似伪装播放器）。欢迎页正文未提取（[同族参考] 常见“欢迎使用…点击继续安装”）；随后弹出的是系统原生管理员授权密码框（[实测机制] Installer 以 root 安装，属真实系统提权框，并非自绘或脚本假密码框——务必与行为1A区分）。按钮：继续 / Agree / Install（系统标准样式）。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 通过下载页/邮件投递仅 25.8KB 的 XAR 格式 PKG，伪装为 FPMPlayer 播放器安装包（TOC 实测含 FPMPlayer.pkg）。
- Step 2 (身份伪装/绕过): 使用有效 Apple Developer ID Installer 证书签名（档案记录主体“Developer ID Installer: Ally Davidson 4DU8QDZ7J7”，deep_gt 未含 codesign 提取字段），Gatekeeper 将其视为可信开发者，零警告放行。
- Step 3 (诱骗界面与交互): Installer 加载 Distribution/welcome.html 欢迎页（资源存在为实测，正文未提取），用户按系统向导点击继续，并被要求输入管理员密码（Installer 原生提权框）。
- Step 4 (关键系统API/命令调用): Installer 以 root 解包 Bom/Payload/Scripts 并执行安装脚本（TOC 四组件齐全为实测；xar_pkg.scripts=[] 脚本内容未提取），外层 XAR 内再嵌套 FPMPlayer.pkg，形成双层安装。
- Step 5 (窃密/持久化/外传): 档案父事件指向在 PKG 内封装恶意 MDM 注册 mobileconfig、诱导管理员纳管并信任私有 CA 以签发任意载荷（[档案关联参考]）；本样本 Payload 未解包，mobileconfig/私有 CA 字节未静态证实。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- xar_pkg.status=ok；toc_files=[Distribution, Resources, welcome.html, FPMPlayer.pkg, Bom, Payload, Scripts, PackageInfo]
- 外层 XAR 内嵌套 FPMPlayer.pkg，子包再含 Bom/Payload/Scripts/PackageInfo：双层 PKG 结构
- 样本体积 25,860 字节（约 25.8KB），与档案“极小体积”描述一致
- xar_pkg.scripts=[]、text_preview=""：安装脚本与欢迎页正文未被 deep_gt 提取（签名主体亦未含于 deep_gt）

> **静态 vs 动态边界诚实声明**：XAR TOC 结构、嵌套 FPMPlayer.pkg 与 25.8KB 体积为静态实测；签名主体来自样本档案记录而非 deep_gt 的 codesign 字段，welcome.html 正文与 Scripts 脚本未提取，MDM/mobileconfig 纳管链为档案关联参考。
<!-- HARMONYOS_REPRO_END -->
