---
title: "[sample] macOS_InstallCore_PixelCloneWizard_DMG_61c94128（InstallCore像素级仿苹果原生安装向导DMG实样：1.79MB捆绑投毒安装器诱骗管理员授权与静默下发多款流氓载荷）"
category: 高危权限诱导
platform: macOS
family: InstallCore
sha256: 61c941280e3f49e176361a1696200ab304a7c10b529e418bf14fae0642d18118
archive_sha256: c7c6da4840fa79e6682b3de0701bf42bd5d7f9b41e9824b7f0d9b2452c45e984
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\61c941280e3f49e1\\installCore.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\InstallCore.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_dmg_installer_bundleware", "third_party_developer_id_signed_payload", "gui_installer_bundle"]
coercion_mechanisms: ["admin_privilege_install_flow"]
evasion_techniques: ["developer_id_signed_payload", "dmg_container_wrapper"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "黑5：侧载 DMG 仿系统原生安装向导（ArkUI 复刻安装器窗口、进度条、EULA、目标磁盘选择）→ 诱导管理员授权，模拟 AuthorizationExecuteWithPrivileges 提权框 → 静默捆绑下发多款流氓载荷；对应鸿蒙 PC 侧载安装包诱导授权场景"
---
# [sample] macOS_InstallCore_PixelCloneWizard_DMG_61c94128（InstallCore像素级仿苹果原生安装向导DMG实样：1.79MB捆绑投毒安装器诱骗管理员授权与静默下发多款流氓载荷）

> **一句话画像**：macOS 历史上影响面最广的捆绑投毒安装器家族 **`InstallCore`** 代表实样 `installCore.dmg`（1.79 MB）：通过搜索引擎盗版/免费软件下载站分发，界面像素级克隆 macOS 原生 `Installer.app` 向导并附带“右键→打开”图文绕过指引，在用户填入管理员密码完成安装的同时静默捆绑下发广告木马、浏览器劫持扩展与配置描述文件。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `61c941280e3f49e176361a1696200ab304a7c10b529e418bf14fae0642d18118` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `InstallCore` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `InstallCore/installCore.dmg` / `DMG` / `1,787,406` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [installCore.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/61c941280e3f49e1/installCore.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\61c941280e3f49e1\installCore.dmg`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [InstallCore.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/InstallCore.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\InstallCore.zip`) |
| 挂载主事件档案 | [[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]] |

## 2. 实际攻击手法与静态逆向实证

- **假安装向导范式源头实证**：与同期 `MacInstaller.dmg`（`6e22a1d9`）、`Xamloader.dmg`（`11ae97b5`）及 `MacVX.dmg`（`c0a0c4ca`）共同构成 macOS 经典 DMG 假安装器样本族，清晰呈现该诱导手法如何演化为今日 `Cthulhu`/`AMOS` 的右键打开+假密码框套路。
- **管理员授权“一票多用”滥用**：用户本意仅为安装单一软件输入一次管理员密码，安装器随即复用特权静默部署多款未披露的持久化组件。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_native_installer_wizard_dmg, macos_admin_password_bundle_dropper`
  - 诱导/胁迫机制：`pixel_cloned_apple_installer_wizard_ui, right_click_open_gatekeeper_bypass_graphic`
  - 规避与对抗特征：`unsigned_1_79mb_dmg_wrapper, dynamic_remote_offer_payload_fetch`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：识别无公证或命中黑名单模板结构的 `InstallCore` 系列 DMG 镜像。
  - **HSDR（高敏行为识别）**：监控下载来源安装器获管理员权后向 `LaunchAgents`/`LaunchDaemons` 或浏览器扩展目录静默批量写入非目标组件。
  - **page-tagger / 3B-Agent**：识别非 `/System/Library/CoreServices/Installer.app` 进程渲染的高仿系统安装向导与“右键打开”规避图。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — DMG 已成功解包，plist 明文暴露 CFBundleName="Installer" 等仿冒身份文本，说明该样本并非加密的不透明二进制，因此 SG 身份/UI 文本层可以分析；但原报告所称像素级仿冒向导与右键绕过图示在 ground_truth 中未得到证实，SG 命中只能停留在身份元数据层面。
- **落盘二进制精确校验**：`SHA-256 = 61c941280e3f49e176361a1696200ab304a7c10b529e418bf14fae0642d18118` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/61c941280e3f49e1/installCore.dmg)

**实证复核摘要**：本地实样 installCore.dmg 的字节数与 SHA-256 均与报告一致，DMG 可成功解包（解压后 4,651,008 字节），内含 2 个 Mach-O，以及具有 Installer.app 风格的 plist（CFBundleIdentifier com.overlaunch.leachy、CFBundleName Installer、可执行体 tirocinium、版本 104.53），并带有第三方个人开发者签名 Maksim Noskov (SHPB74W374)。但 ground_truth 中未见像素级仿冒向导、右键绕过图示或动态远程载荷拉取字符串，URL 仅为 purl[.]org 与 iec[.]ch 两个 XML 命名空间，因此原报告中的相应定性无法在本地字节层面证实。静态分析边界：行为文本证据有限，捆绑投毒与授权诱导只能依据元数据与 bundle 结构推断，其具体 UI 欺骗形态尚需动态验证补充。

**本地磁盘实测证据锚点**：
- 本地 installCore.dmg 实测 1,787,406 字节、SHA-256 61c94128…d18118，与报告一致；DMG 解包成功，decompressed_size 为 4,651,008 字节
- 解包 plist 显示 CFBundleIdentifier com.overlaunch.leachy、CFBundleName Installer、CFBundleExecutable tirocinium、版本 104.53；内含 2 个 Mach-O、无安装脚本
- 证书链为 "Developer ID Application: Maksim Noskov (SHPB74W374)"；解包内可见 URL 仅 hxxp://purl[.]org/dc/elements/1[.]1/ 与 hxxp://www[.]iec[.]ch

**自查纠偏记录（较旧版报告修正项）**：
- 报告称“无代码签名 / CodeSign ID N/A”，但本地解包后拿到的证书为 Developer ID Application: Maksim Noskov (SHPB74W374)；说明它并非无签名，而是带有第三方个人开发者签名
- 报告称存在像素级克隆苹果安装向导、右键→打开 Gatekeeper 绕过图示与动态远程拉取载荷，但这些 UI 与行为字符串以及下载 URL 在 ground_truth 中均无对应证据（可见 URL 仅 purl[.]org 与 iec[.]ch 两个 XML 命名空间）
- 自动化初筛标记 E2-UNEXTRACTED-DMG 与本地实测 unpacked_dmg status=ok（已解包出 plist、证书与 Mach-O）相互矛盾
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：黑5：侧载 DMG 仿系统原生安装向导（ArkUI 复刻安装器窗口、进度条、EULA、目标磁盘选择）→ 诱导管理员授权，模拟 AuthorizationExecuteWithPrivileges 提权框 → 静默捆绑下发多款流氓载荷；对应鸿蒙 PC 侧载安装包诱导授权场景
- **界面诱骗规格（UI 复现要素）**：[实测字节] DMG 挂载窗口带背景图（has_bg_image=true），内含应用『Installer』（executable=tirocinium、bundle_id=com.overlaunch.leachy），ObjC 类 ICInstallerViewController/ICInstallationStep 证实为分步 GUI 安装向导；[同族参考] 像素级复刻 macOS 原生安装器外观（标题、进度条、『继续/安装/同意』按钮、EULA 与目标磁盘页），诱导用户在系统管理员授权框输入密码后静默捆绑多款流氓载荷；逐字文案未在静态字符串中直出，位于 nib/本地化资源

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): DMG 容器投递（has_bg_image=true 的定制安装背景），用户双击挂载并运行『Installer』（tirocinium）
- Step 2 (身份伪装/绕过): 使用 Developer ID Application: Maksim Noskov (SHPB74W374) 的合法签名（signing_id=MLLRQQy），配合仿原生安装向导界面降低戒备（ICInstallerViewController 等类名实证）
- Step 3 (诱骗界面与交互): 按 ICInstallationStep 分步引导，EULA/进度条营造正规安装观感，诱导点击继续/安装（[同族参考] 像素级仿苹果安装向导）
- Step 4 (关键系统API/命令调用): NSAlert/NSWorkspace 展示告警并打开目标；AuthorizationCreate + AuthorizationExecuteWithPrivileges 触发真实系统管理员授权；NSTask 执行安装命令；ICJavaScriptInstaller + WebKit 运行 JS 安装脚本；ICEncryptedFileURLProtocol 拉取加密配置（[实测字节] 符号/类名）
- Step 5 (窃密/持久化/外传): 管理员授权后静默下发多款捆绑流氓/广告载荷，写入持久化并修改浏览器扩展（[同族参考] InstallCore 家族已知分发行为）

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- _AuthorizationCreate / _AuthorizationExecuteWithPrivileges（Security.framework 管理员授权提权符号，第 2 个 inner Mach-O 实证）
- _OBJC_CLASS_$_NSAlert / _OBJC_CLASS_$_NSTask / _OBJC_CLASS_$_NSWorkspace；ObjC 类 ICInstallerViewController、ICInstallationStep、ICJavaScriptInstaller、ICEncryptedFileURLProtocol
- code_sig：signed=true，signing_id='MLLRQQy'，certs='Developer ID Application: Maksim Noskov (SHPB74W374)'，entitlements=[]
- DMG：has_bg_image=true；Info.plist bundle_id='com.overlaunch.leachy'、bundle_name='Installer'、executable='tirocinium'、LSUIElement=false

> **静态 vs 动态边界诚实声明**：DMG 结构、Info.plist、Developer ID 签名证书、Objective-C 类与 Security 提权 API 均由 deep_gt 静态实证；安装向导逐字文案存于 nib/本地化资源未直出，静默捆绑的具体载荷清单与安装后行为按 InstallCore 同族知识补充并标注[同族参考]
<!-- HARMONYOS_REPRO_END -->
