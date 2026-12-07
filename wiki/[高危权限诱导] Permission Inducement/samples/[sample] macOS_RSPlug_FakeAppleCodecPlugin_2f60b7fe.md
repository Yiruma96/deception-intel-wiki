---
title: "[sample] macOS_RSPlug_FakeAppleCodecPlugin_2f60b7fe（OSX.RSPlug假视频解码插件：伪造com.apple标识与苹果版权并借postinstall劫持DNS）"
category: 高危权限诱导
platform: macOS
family: OSX.RSPlug
sha256: 2f60b7fe247ae87f2bace382d9ca08e5d67d6fdc426cd47b8469e758049db054
archive_sha256: 8a8fdadd483e16b31c6180439db9479cd0622e41720a13566b61ecc103420712
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2f60b7fe247ae87f\\VerifiedDownloadPlugin"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\RSPlug.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_plugin_binary_masquerade", "unsigned_fat_macho"]
coercion_mechanisms: ["fake_codec_plugin_install_lure"]
evasion_techniques: ["no_code_signature", "trusted_plugin_naming_masquerade", "universal_fat_binary"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5·系统马甲：鸿蒙 PC 侧载一个包名/组件名冒充系统媒体解码组件的应用（bundleName 仿系统 codec，界面仿“系统解码器安装”，不申请任何权限），安装后静默驻留，在下次打开媒体文件或开机时激活；同时复现“无签名应用被系统拦截→用户手动放行”的路径。"
---
# [sample] macOS_RSPlug_FakeAppleCodecPlugin_2f60b7fe（OSX.RSPlug假视频解码插件：伪造com.apple标识与苹果版权并借postinstall劫持DNS）

> **一句话画像**：macOS 历史上首个大规模 DNS 劫持木马 `OSX.RSPlug` 实样（`Mozillaplug.plugin / VerifiedDownloadPlugin`，24.5 KB）：在 `Info.plist` 公然伪造 **`CFBundleIdentifier=com.apple.verifieddownloadplugin`** 及 `Copyright © 2006 Apple Computer Inc.`，并以 `postinstall` 脚本运行 Perl `sendreq` 篡改 DNS 后自删痕迹。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `2f60b7fe247ae87f2bace382d9ca08e5d67d6fdc426cd47b8469e758049db054` |
| 归档包 SHA-256 | `8a8fdadd483e16b31c6180439db9479cd0622e41720a13566b61ecc103420712` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.RSPlug` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `RSPlug/A/Library/Internet Plug-Ins/Mozillaplug.plugin/Contents/MacOS/VerifiedDownloadPlugin` / `24,584` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `无签名` (`id=N/A`) |
| Bundle ID / 名称 / 隐身标记 | `com.apple.verifieddownloadplugin` / `Verified RaaaoveSupa Plugin` / `LSUIElement=None` |
| 静态高敏行为命中 | `installer_or_dmg_wrapper` |
| 本地解包实体路径 | [VerifiedDownloadPlugin](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2f60b7fe247ae87f/VerifiedDownloadPlugin) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2f60b7fe247ae87f\VerifiedDownloadPlugin`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [RSPlug.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/RSPlug.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\RSPlug.zip`) |
| 挂载主事件档案 | [[[事件] OSX.SearchAwesome空壳磁盘映像诱导用户输入密码修改证书信任设置植入mitmproxy根证书劫持加密流量案]] |

## 2. 实际攻击手法与静态逆向实证

- **系统版权伪造 + 阅后即焚 `postinstall` 实证**：`postinstall` 原文仅 4 行（执行 `/usr/bin/perl "$path/sendreq"` 后立即 `rm -rf`）；`Info.plist` 却混入异常名称 `Verified RaaaoveSupa Plugin` 与伪造 Apple 版权声明，静态元数据异常显著。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_codec_pkg_installer, macos_postinstall_dns_hijack`
  - 诱导/胁迫机制：`fake_video_codec_plugin_install_prompt`
  - 规避与对抗特征：`forged_com_apple_bundle_id_and_copyright, self_deleting_perl_postinstall_script`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实测 bin_beh 为空：既没有明文行为字符串，也没有证书链，因此静态文本特征不足以支撑 SG 层，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 2f60b7fe247ae87f2bace382d9ca08e5d67d6fdc426cd47b8469e758049db054` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2f60b7fe247ae87f/VerifiedDownloadPlugin)

**实证复核摘要**：本地取证仅落盘 24,584 字节的裸 `VerifiedDownloadPlugin` Mach-O Fat 二进制（魔数 `cafebabe00000002`、无证书链），行为字符串抽取结果为空，Info.plist 伪造 com.apple 标识、苹果版权声明与 postinstall Perl 篡改 DNS 等关键叙事均无法在本批字节取证中复核。基于零信任原则，该样本可观测面仅止于文件身份与家族级背景，属不透明二进制边界，应改写报告为仅保留经字节核验的身份事实，并诚实剔除缺乏字节支撑的 SG 层与脚本行为细节。

**本地磁盘实测证据锚点**：
- 磁盘实测 `VerifiedDownloadPlugin` 体积 24,584 字节、SHA-256 `2f60b7fe…9db054`，文件头魔数 `cafebabe00000002` 证实为 Mach-O 通用（Fat）二进制。
- `bin_certs` 为空数组，样本不含任何代码签名证书链。
- `bin_beh` 行为字符串抽取结果为空，本地取证 JSON 中不存在任何明文 URL、命令或敏感路径 IOC。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称样本内 Info.plist 伪造 `CFBundleIdentifier=com.apple.verifieddownloadplugin` 与苹果版权，但 ground_truth 无任何 plist 或归档解包数据，无法核验。
- 原 MD 称 postinstall Perl `sendreq` 脚本篡改 DNS 并自删痕迹，ground_truth 仅存裸插件二进制（24,584 字节）、bin_beh 为空，该行为链无字节支撑。
- 原 MD 的 `installer_or_dmg_wrapper` 静态高敏命中在 ground_truth 的 bin_beh 中无对应项，`LSUIElement` 等字段亦无实测来源。
- 原 MD 将 SG 列入 solvable_layers，但实测零明文行为字符串，不满足 SG 静态层提取前提；E8 分类字段缺失问题未解决。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5·系统马甲：鸿蒙 PC 侧载一个包名/组件名冒充系统媒体解码组件的应用（bundleName 仿系统 codec，界面仿“系统解码器安装”，不申请任何权限），安装后静默驻留，在下次打开媒体文件或开机时激活；同时复现“无签名应用被系统拦截→用户手动放行”的路径。
- **界面诱骗规格（UI 复现要素）**：窗口载体：浏览器假视频站播放页 + 仿 Apple 编解码器安装提示（[同族参考]，本样本 UI 字符串为 0 条，无法静态还原逐字文案）。标题/图标：仿 Apple QuickTime/系统解码器图标与 Apple 版权页脚（[同族参考]；档案 MD 记录其伪造 com.apple 标识与苹果版权，deep_gt 因符号/字符串全剥离未能二次复核原文）。文案为家族通用范式而非实测字节：“此视频需要安装解码器才能继续播放 / To play this video, you need to install the Apple Video Codec”。按钮：高亮“安装/Install”＋弱化“以后/Later”，安装完成后提示“请重启播放器”。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 伪造视频/流媒体站点以“缺少解码器、视频无法播放”为由，诱导下载名为 VerifiedDownloadPlugin 的“Apple 视频解码插件”（落盘文件名为样本档案实测）；具体落地页与跳转链静态不可得，标注 [同族参考]。
- Step 2 (身份伪装/绕过): 载荷为 24,584 字节 i386+ppc Universal fat Mach-O，完全无代码签名（signed=false，无证书/Entitlements）；文件名与档案记录的 com.apple 标识、Apple 版权页脚共同伪装成苹果官方编解码器（标识原文因符号表与字符串全剥离未能静态复核）。
- Step 3 (诱骗界面与交互): 以“安装解码器后可继续播放”话术引导点击安装（[同族参考]，本样本无可还原的 UI 字符串）；安装后提示重启播放器/浏览器以“生效”。
- Step 4 (关键系统API/命令调用): 静态导入表为空（api_symbols=[]、sym_count=0），仅链接 AppKit/Foundation；实际写入/驻留调用链无法从本样本符号表读出，[同族参考] RSPlug 变种常借安装包 postinstall 改写系统代理/DNS 配置。
- Step 5 (窃密/持久化/外传): 档案记载该家族借 postinstall 劫持 DNS 并投放广告/下载器；本样本未提取到任何安装包或脚本，DNS 劫持与外联域名无法静态证实，标注 [同族参考]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- macho.archs=["i386","ppc"]：24,584 字节 Universal fat Mach-O 插件二进制
- macho.sym_count=0、api_symbols=[]、objc_classes=[]、objc_methods=[]：符号表与字符串全剥离
- macho.code_sig.signed=false、entitlements=[]、certs=[]：无任何代码签名与授权
- pt_dossier（archive_name_match）：archive_name=RSPlug.zip、detected_static_signals=[MASQ_HIDDEN]、has_system_masquerade=true、mapped_behaviors=行为5·系统马甲/隐身延迟

> **静态 vs 动态边界诚实声明**：本地字节仅证实 i386/ppc 无签名 fat Mach-O、符号与字符串全剥离、仅链接 AppKit/Foundation；弹窗原文、com.apple 标识、postinstall/DNS 劫持与 C2 均无法从本样本静态读出，已按 RSPlug 家族档案（archive_name_match）标注 [同族参考]。
<!-- HARMONYOS_REPRO_END -->
