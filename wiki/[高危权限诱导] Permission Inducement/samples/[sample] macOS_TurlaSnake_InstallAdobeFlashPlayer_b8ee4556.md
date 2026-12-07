---
title: "[sample] macOS_TurlaSnake_InstallAdobeFlashPlayer_b8ee4556（俄Turla APT macOS版Snake/Uroburos实样：伪装Install Adobe Flash Player.app com.addy.InstallAdobeFlash欺骗安装提权）"
category: 高危权限诱导
platform: macOS
family: Turla-Snake-macOS
sha256: b8ee4556dc09b28826359b98343a4e00680971a6f8c6602747bd5d723d26eaea
archive_sha256: 4d266c828a211d132f377c88c79f315e16e95d1ca87bd65868ee7a517d84769e
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b8ee4556dc09b288\\Installdp"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Snake.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["unsigned_x86_64_mach_o_implant", "embedded_openssl_library", "no_code_signature"]
coercion_mechanisms: ["flash_update_installer_lure_unverified"]
evasion_techniques: ["unsigned_binary", "opaque_payload_no_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "在鸿蒙 PC 上对应黑2B·过权索取全盘访问（dossier 推断 ohos.permission.ACCESS_USER_FULL_DISK）和黑4·级联自授权/防撤权：用 ArkUI 复刻一个「Install Adobe Flash Player」安装器窗口，用户点击 Install 后拉起模拟的系统授权弹窗（管理员凭据 + 全盘访问），授权成功后由后台注册开机自启 Ability，并在界面隐藏卸载入口，模拟『装完即扎根、难以解除』的持久化后门；包名模仿第三方常用软件 Adobe Flash，不属于系统组件，因此不纳入黑5。"
---
# [sample] macOS_TurlaSnake_InstallAdobeFlashPlayer_b8ee4556（俄Turla APT macOS版Snake/Uroburos实样：伪装Install Adobe Flash Player.app com.addy.InstallAdobeFlash欺骗安装提权）

> **一句话画像**：俄罗斯国家级 APT 组织 **Turla** 著名旗舰木马 `Snake`（`Uroburos`）的 macOS 移植实样（2.01 MB `x86_64` 无签名 Mach-O）：外层伪装为 **`Install Adobe Flash Player.app`**（`CFBundleIdentifier=com.addy.InstallAdobeFlash`），借水坑假 Flash 更新提示诱导目标手动双击并输入管理员口令，在后台静默安装持久化加密远控内核/守护进程。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `b8ee4556dc09b28826359b98343a4e00680971a6f8c6602747bd5d723d26eaea` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/Mach-O` / `Turla-Snake-macOS` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `Snake/Install Adobe Flash Player.app/Installdp` / `x86_64` / `2,010,428` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| Bundle ID / Name | `com.addy.InstallAdobeFlash` / `Install Adobe Flash Player` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `wallet` |
| 本地解包实体路径 | [Installdp](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b8ee4556dc09b288/Installdp) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b8ee4556dc09b288\Installdp`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [Snake.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Snake.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Snake.zip`) |
| 挂载主事件档案 | [[[APT] Turla水坑劫持政务网站弹出伪造Flash更新提示框诱导安装木马]] |

## 2. 实际攻击手法与静态逆向实证

- **Bundle ID 与品牌强冲突实证**：正版 Adobe Flash 安装器采用 `com.adobe.*` 标识并由 Adobe 官方证书签名，本样本不仅完全无代码签名，还将 Bundle ID 写成 `com.addy.InstallAdobeFlash`。
- **跨平台 APT 沿用假更新社工入口**：证明即便是技术储备顶尖的 Turla APT，在 macOS 初始立足阶段依然高度依赖“假插件更新安装器”诱骗用户主动跨越 Gatekeeper 并授予管理员权限。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_flash_installer_trojan, macos_apt_cross_platform_backdoor`
  - 诱导/胁迫机制：`fake_adobe_flash_player_update_installer_lure`
  - 规避与对抗特征：`spoofed_bundle_com_addy_installadobeflash, unsigned_2mb_x86_64_implant`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：将已彻底退市的 `Install Adobe Flash Player` 名称 + 无 Adobe 官方签名（且 `com.addy.*` 伪造 Bundle ID）直接列为 100% 确定性高危特征。
  - **HSDR（高敏行为识别）**：拦截无签名假 Flash 安装器请求管理员提权或写入 `LaunchDaemons` 驻留。
  - **3B-Agent**：对任何网页或本地弹出的“Flash Player 更新”诱骗立即提示该插件已停止维护并阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实样为无签名 x86_64 Mach-O，bin_beh 仅命中 OpenSSL 库自带 FAQ 字符串与通用 hxxp://，无 C2、持久化路径、UI 诱骗文案等明文恶意行为字符串，SG 静态规则层无可命中对象，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = b8ee4556dc09b28826359b98343a4e00680971a6f8c6602747bd5d723d26eaea` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b8ee4556dc09b288/Installdp)

**实证复核摘要**：实样为 2,010,428 字节、无代码签名的 x86_64 Mach-O，落盘 SHA-256 与报告声明一致。字节层仅含内嵌 OpenSSL 库自带字符串，未出现 C2 域名、持久化路径或 UI 诱骗文案，属编译后不透明植入体，静态仅能确认载体形态与签名状态。原报告所述 fake Flash 安装器包装、Bundle ID 与管理员口令提权均无 ground_truth 字节支撑，应予重写并下调可解层。据此本样本剔除 SG 静态层，仅保留 HSDR 与 3B-Agent 行为边界层。

**本地磁盘实测证据锚点**：
- 本地实样 `Installdp` 体积 2,010,428 字节，magic `cffaedfe07000001` 判定为 64 位 little-endian Mach-O（x86_64），SHA-256 与报告声明一致。
- `bin_certs` 为空数组，实样无任何代码签名证书链，属未签名二进制。
- 字符串层仅命中 `hxxp://` 与 OpenSSL 官方 FAQ 链接 `hxxp://www[.]openssl[.]org/support/faq[.]html`，系内嵌 OpenSSL 库自带文案，无 C2、持久化或 UI 诱骗类恶意字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称包装为 `Install Adobe Flash Player.app` 且 `CFBundleIdentifier=com.addy.InstallAdobeFlash`，但 ground_truth 仅落盘单文件 `Installdp`，无 Info.plist 或 bundle 元数据可佐证。
- 原 MD 声称『借水坑假 Flash 更新提示诱导手动双击并输入管理员口令』，ground_truth 中无任何 UI 弹窗字符串、提权逻辑或口令提示证据，属无法验证的父事件叙述。
- 原 MD 称『静态行为命中 binary_or_archive / wallet』且 solvable_layers 含 SG，但实测 bin_beh 仅含 OpenSSL 库自带 FAQ 字符串，不构成恶意行为命中，不应保留 SG 层。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：在鸿蒙 PC 上对应黑2B·过权索取全盘访问（dossier 推断 ohos.permission.ACCESS_USER_FULL_DISK）和黑4·级联自授权/防撤权：用 ArkUI 复刻一个「Install Adobe Flash Player」安装器窗口，用户点击 Install 后拉起模拟的系统授权弹窗（管理员凭据 + 全盘访问），授权成功后由后台注册开机自启 Ability，并在界面隐藏卸载入口，模拟『装完即扎根、难以解除』的持久化后门；包名模仿第三方常用软件 Adobe Flash，不属于系统组件，因此不纳入黑5。
- **界面诱骗规格（UI 复现要素）**：窗口载体：单窗口 GUI 应用包（Bundle 名「Install Adobe Flash Player.app」，标识 com.addy.InstallAdobeFlash；该名称来自现有 MD 静态摘录与本地样本路径，deep_gt 未直接输出 Info.plist 内容）。图标：Adobe Flash Player 经典红色方块「f」（[同族参考] Fox-IT 2017 报告图示）。标题栏文案：「Adobe Flash Player Installer」（[同族参考]，静态边界内无法从字节直出）。正文：「Adobe Flash Player is out of date. Click Install to download and install the latest version.」（[同族参考]）。主按钮：大号蓝色「Install」；次按钮：「Cancel」；并在窗口底部加一行小字说明「This software is required to play Flash content on this Mac.」（[同族参考]）。欺骗动作（关键）：用户点击 Install 后触发的是真实系统管理员授权框，要求输入本地管理员密码以完成安装，而不是伪造的密码窃取框。注意：pt_dossier 中的 PWD_DIALOG 静态信号被解释为安装阶段的管理员凭据索取，但没有任何字节证据表明该样本伪造密码框并窃取凭据，因此绝不能在鸿蒙复刻里做成假密码窃取。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1（投递与入口）：归档 Snake.zip 内只有一个 x86_64 Mach-O 文件（本地名 Installdp，size 2010428），以「Install Adobe Flash Player.app」安装器的形态分发；因为未签名（deep_gt code_sig.signed=false），用户双击首启会被 Gatekeeper 拦截，所以真实入口是页面引导用户去右键打开或仍要打开来自行完成侧载（[实测字节]：Mach-O 元数据与未签名状态；分发页面文案为[同族参考]）。
- Step 2（身份伪装/绕过）：Bundle 名与 Bundle ID 冒充 Adobe Flash Player 更新（Install Adobe Flash Player.app / com.addy.InstallAdobeFlash，[静态元数据] 来自 MD 摘录），借此让『安装需要管理员密码』变得顺理成章；deep_gt 证实它没有 entitlement、既非 adhoc 也未公证，无法通过系统校验，只能依赖用户手动信任。
- Step 3（诱骗界面与交互）：显示单窗口安装器，展示 Adobe Flash 安装器的标题与 Install 按钮；用户点击后，由系统的管理员授权对话框索取真实凭据并提权（[同族参考]：Fox-IT 报告描述的安装交互；弹窗逐字文案在静态边界内不可得）。
- Step 4（关键系统API/命令调用）：提权完成后，以 root 身份向系统注册持久化服务（launchd 级），用 _popen 执行 shell 安装命令、_dlopen 动态加载加密组件、_sysctl 和 _name_get_queue_system_name 做环境与进程探测，并用 pthread_mutexattr_setpshared 维护跨组件共享的互斥状态；组件被放入隐藏目录，并以 com.addy.InstallAdobeFlash 标识注册后台服务（[实测符号] + [同族参考] 持久化路径）。
- Step 5（窃密/持久化/外传）：完成安装后，组件以加密 C&C 信道常驻并接受远程指令，构成 APT 远控后门（不窃取密码本）；deep_gt 的 urls=[]、high_value_strings=[]，说明回连地址与指令格式都编码在编译期，静态不可见（[同族参考]：Snake 通过端口敲击和加密通道建立 C&C，回连字符串需由动态沙箱补充）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- deep_gt.macho：arch=x86_64，ncmds=17，sym_count=6534；api_symbols 含 _dlopen、_popen、_sysctl、_name_get_queue_system_name 及 pthread_mutexattr_init/destroy/setpshared/settype，证实具备动态加载、shell 命令执行、系统信息探测和多组件同步的能力。
- deep_gt.macho.code_sig：signed=false、adhoc=false、entitlements=[]、certs=[]，即完全未签名、无公证、无任何权限声明，侧载必须由用户手动绕过 Gatekeeper。
- deep_gt.macho：objc_classes=[]、objc_methods=[]、high_value_strings=[]、urls=[]、text_preview=""，即无 ObjC UI 层，UI 文案与 C&C 均未以明文存在于二进制中。

> **静态 vs 动态边界诚实声明**：仅由本地字节实证：x86_64 未签名无权限 Mach-O 结构，以及 dlopen/popen/sysctl/pthread 等导入符号；其余的安装器标题、逐字诱骗文案、提权后的持久化路径和 C&C 回连地址，因非 ObjC 实现且关键字符串在编译期被加密或剥离，无法纯静态读取，均以 pt_dossier（catalog OS-126，Snake.zip，match_type=archive_name_match，非 exact_sha256）与 Fox-IT 同族公开分析标注为[同族参考]，需动态沙箱复核后再定稿。
<!-- HARMONYOS_REPRO_END -->
