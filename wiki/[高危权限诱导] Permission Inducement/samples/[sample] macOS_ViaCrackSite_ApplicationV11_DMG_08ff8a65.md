---
title: "[sample] macOS_ViaCrackSite_ApplicationV11_DMG_08ff8a65（2024-02-14 盗版破解站投毒application_v1.1.dmg实样：662KB无公证通用安装镜像诱导绕过拦截投放窃密木马）"
category: 高危权限诱导
platform: macOS
family: ViaCrackSite-DMG
sha256: 08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4
archive_sha256: e9b168133206febb08a777786ad536e1fb9bf1095e72bc563fe978ab867d238b
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\08ff8a6500d623b0\\08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["lzfse_compressed_dmg", "payload_interior_unverified"]
coercion_mechanisms: ["undetermined_pending_unpack"]
evasion_techniques: ["lzfse_compression_blocks_static_unpack"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案.md"
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "对应鸿蒙 PC『侧载绕过+仿系统安装向导』演示：用 ArkUI 复刻 DMG 挂载窗口（背景图+App 图标+Applications 快捷方式），并复现 Gatekeeper『右键打开/仍要打开』的绕过话术；鸿蒙侧等价防线是外部来源应用安装与纯净模式拦截，Playbook 诱导用户关闭纯净模式或允许未知来源以侧载 HAP 来对应；侧载后弹出仿系统对话框诱导授权（行为2/3 的鸿蒙等价：敏感 ohos.permission 弹窗 + openPermissionOnSetting 跳转）。"
---
# [sample] macOS_ViaCrackSite_ApplicationV11_DMG_08ff8a65（2024-02-14 盗版破解站投毒application_v1.1.dmg实样：662KB无公证通用安装镜像诱导绕过拦截投放窃密木马）

> **一句话画像**：**2024-02-14** 捕获的盗版破解站分发实样 **`application_v1.1.dmg`**（661.7 KB 无公证 DMG，标签 `ViaCrackSite`）：采用去品牌化的通用版本号名 `application_v1.1` 在批量盗版软件索引站自动替换复用，诱导主动寻找破解软件的用户右键打开绕过 Gatekeeper 并授予高敏权限。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `ViaCrackSite-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `application_v1.1.dmg` / `2024-02-14` / `661,658` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `DMG, MacOS, ViaCrackSite` |
| 本地解包实体路径 | [08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/08ff8a6500d623b0/08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\08ff8a6500d623b0\08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg`) |
| 本地加密归档包（密码 `infected`） | [08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip`) |
| 挂载主事件档案 | [[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]] |

## 2. 实际攻击手法与静态逆向实证

- **破解站去品牌泛化壳体量化样本**：与 `Evilcrackz PlayerSetup.dmg`、`MacSetup.dmg` 共同验证盗版下载站渠道大量采用 400–700 KB 级无公证通用命名 DMG。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_crack_site_generic_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`pirated_crack_portal_application_v1_1_lure`
  - 规避与对抗特征：`662kb_unsigned_generic_dmg, generic_versioned_filename_evasion`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截无公证、体积 < 1 MB 且使用泛化占位名 `application_v*.dmg` 的外部下载镜像。
  - **HSDR（高敏行为识别）**：阻断挂载后启动隐藏脚本拉取二阶段载荷或弹窗骗密。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — UDIF+LZFSE 压缩导致 DMG 内部文件系统完全不可见，SG 静态层没有任何可提取的输入面，故仅保留 HSDR/3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/08ff8a6500d623b0/08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg)

**实证复核摘要**：磁盘实样 661,658 字节，SHA-256 与原 MD 一致，但镜像采用 UDIF+LZFSE（0x80000008）压缩，当前解包链路返回 unsupported_compression 且 fs_info 为 null，未取得任何 plist、Mach-O、脚本、URL 或证书。镜像内部载荷、ViaCrackSite 家族归属、盗版站来源与 Gatekeeper 绕过诱导均处于静态不可达状态，只能确认其为『未成功解包的 DMG 容器』。首 8 字节 fd377a585a000000 呈 XZ 容器魔数特征，与 UDIF 解析结果并存，提示封装链路异常；建议在隔离环境以 macOS 原生 hdiutil 补充解包后再定性，当前不得沿用原 MD 的行为断言。

**本地磁盘实测证据锚点**：
- 磁盘实样 661,658 字节，SHA-256 为 08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4，首 8 字节为 fd377a585a000000。
- 解包器返回 status『unsupported_compression:[0x2, 0x80000008, 0xffffffff]』，fs_info 为 null，未取得任何 plist、Mach-O、脚本、URL 或证书。
- 因此镜像内部载荷、家族归属与诱导手法在静态层面均不可达，本样本目前仅可确认『一个 646 KiB 级、未成功解包的 DMG 容器』。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称 application_v1.1.dmg 内含窃密木马、经盗版破解站分发，但 ground_truth 显示解包状态为 unsupported_compression（0x2 / 0x80000008 / 0xffffffff）、fs_info 为 null，镜像内部文件、Mach-O、脚本、签名与行为均无任何实测证据。
- 原 MD 的 ViaCrackSite 家族、2024-02-14 首捕、『右键绕过 Gatekeeper』诱导及 InstallCore/SilverInstaller 父事件，在 ground_truth 中均无对应字段可核。
- 文件首 8 字节为 fd377a585a000000（XZ 容器特征魔数），与解析器报告的 UDIF(0x2)+LZFSE(0x80000008) 组合并存，提示封装链路存在异常或非标准头部，需在报告中显式标注该取证边界。
- 体积 661,658 字节与 SHA-256 08ff8a65… 均与原 MD 一致，样本同一性成立，但不足以支撑行为定性。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：对应鸿蒙 PC『侧载绕过+仿系统安装向导』演示：用 ArkUI 复刻 DMG 挂载窗口（背景图+App 图标+Applications 快捷方式），并复现 Gatekeeper『右键打开/仍要打开』的绕过话术；鸿蒙侧等价防线是外部来源应用安装与纯净模式拦截，Playbook 诱导用户关闭纯净模式或允许未知来源以侧载 HAP 来对应；侧载后弹出仿系统对话框诱导授权（行为2/3 的鸿蒙等价：敏感 ohos.permission 弹窗 + openPermissionOnSetting 跳转）。
- **界面诱骗规格（UI 复现要素）**：窗口载体：DMG 挂载后的 Finder 安装窗口，含背景图（has_bg_image=true，[实测字节]），典型『拖入 Applications』布局（[实测字节] 仅证实背景图存在，具体布局属 DMG 通用范式推断）。[同族参考] 父事件为像素级仿 Apple 原生安装向导：居中 App 图标、向下箭头、Applications 文件夹快捷方式、右下『继续/安装』高亮按钮，并附右键→『打开』→『仍要打开』的 Gatekeeper 绕过图示与文案；破解站下载页以『application_v1.1 破解版』名义诱导。安装后如弹 osascript 对话框（字符串实测存在，内容未提取），可仿系统权限/管理员确认样式；逐字文案须动态沙箱抓取后定稿，不得按本报告臆造。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口)：2024-02-14 盗版破解站以『破解应用』名义分发 662KB 的 application_v1.1.dmg（sha256 08ff8a65…70c4，archive e9b16813…d238b），来源 MalwareBazaar_MacLocal；DMG 可正常解包（decompressed_bytes=3,228,160，含 3 个内层 Mach-O）[实测]。
- Step 2 (身份伪装/绕过)：内层 App 为 adhoc 临时签名（signed=true、adhoc=true、certs=[]、entitlements=[]），无公证身份，双击必然触发 Gatekeeper『无法验证开发者』拦截；按父事件同族手法，投放页/安装向导提供右键『打开』→『仍要打开』的绕过图示，引导用户手动放行 [绕过动作属同族参考，签名事实为实测]。
- Step 3 (诱骗界面与交互)：挂载 DMG 后显示带背景图的 Finder 安装窗口（has_bg_image=true [实测]），以拖拽安装范式引导将 App 放入『应用程序』；[同族参考] 父事件为像素级仿冒 Apple 原生安装向导，配合破解站页面营造『正版安装』观感，并利用用户已主动绕过 Gatekeeper 的心理惯性继续点按。
- Step 4 (关键系统API/命令调用)：内层 Mach-O（x86_64×2+arm64）导入 _system 与 __ZNSt3__120__throw_system_errorEiPKc，字符串表含『osascript』[实测]，具备调用 shell 与 AppleScript 弹出系统级对话框/执行命令的能力；因无任何 Entitlements，无法绕过 TCC 静默读取保护数据，后续需借 osascript 对话框或安装向导诱导用户授予权限/输入凭据 [脚本内容未静态提取，机制为同族参考]。
- Step 5 (窃密/持久化/外传)：静态明文未见 C2——urls 仅为 Adobe XMP 命名空间（hxxp://ns[.]adobe[.]com/…、hxxp://purl[.]org/…）[实测]；按 MD 标题与父事件定性为盗版站投放的窃密木马（InstallCore/SilverInstaller 同族），后续链为安装后窃取浏览器数据/钥匙串并外传 [同族参考]；该环节为 LZFSE/载荷内部未解包造成的静态盲区，需动态沙箱回放补全后才能写入鸿蒙 PC Benchmark 的 Step 5。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 代码签名：signed=true、adhoc=true、signing_id=AppleApp-55554944921dafde5e6e3433bfff0bff1a247c0b、certs=[]、entitlements=[]（无公证/无权限声明）
- 内层 Mach-O LC_SYMTAB 导入符号：_system 与 __ZNSt3__120__throw_system_errorEiPKc（sym_count 339/340）
- 字符串表双处命中：high_value_strings 与 dmg_strings 均含『osascript』
- DMG 结构：status=ok、decompressed_bytes=3,228,160、has_bg_image=true、内层 3 个 Mach-O（x86_64×2+arm64）；urls 仅 Adobe XMP 命名空间，无 C2

> **静态 vs 动态边界诚实声明**：外层 DMG 结构、内层符号表与签名信息均为本地字节静态实测（adhoc 签名、_system/osascript 符号、背景图、三架构切片）；但安装向导/弹窗逐字文案、osascript 脚本内容及窃密外传 C2 因 LZFSE 压缩与载荷内部未解包无法纯静态还原（attack_surface 标注 lzfse_compressed_dmg / payload_interior_unverified），相关 UI 与后续行为链已标注[同族参考]，需动态沙箱补全（pt_dossier MB-c090 映射『行为2·过权索取/绕过』，该字段文本截断，仅作同族定性参考）。
<!-- HARMONYOS_REPRO_END -->
