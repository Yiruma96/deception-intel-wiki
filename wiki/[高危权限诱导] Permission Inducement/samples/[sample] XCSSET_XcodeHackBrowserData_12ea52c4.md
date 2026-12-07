---
title: "[sample] XCSSET_XcodeHackBrowserData_12ea52c4（寄生Xcode工程的恶意AppleScript+内嵌Universal Fat HackBrowserData全量窃密）"
category: 密码框诱导
platform: macOS
family: XCSSET
sha256: 5a212c5ce1e0f41e721ce0940afb381b694a2e32a6d19c1d2210f703636362df
archive_sha256: 68359cf878364d6f372d6e9cc302f546491abe992ed3ef60e61b5a39ec27f97b
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\12ea52c4089d100e\\inner_extracted\\5a212c5c_b.sh"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\XCSSET.zip"
attack_surface: ["macos_xcode_project_infection", "macos_browser_data_theft_tooling", "bundled_hackbrowserdata"]
coercion_mechanisms: ["trojanized_xcode_project_bundle", "developer_toolchain_trust_abuse"]
evasion_techniques: ["base64_encoded_applescript", "no_plaintext_iocs"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, XCSSET]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为2B·过权索取全盘访问"
harmony_demo_mapping: "黑2B（借开发构建脚本/合法宿主继承权限窃取浏览器数据与本地敏感文件，对应 ohos.permission.ACCESS_USER_FULL_DISK 与应用沙箱边界）"
---
# [sample] XCSSET_XcodeHackBrowserData_12ea52c4（寄生Xcode工程的恶意AppleScript+内嵌Universal Fat HackBrowserData全量窃密）

> **一句话核心结论**：真实 Objective-See `XCSSET.zip` 双代实测包（`XCSSET.A` 伪造 `Xcode.app` 置 `LSUIElement=True` 与编译态 `main.scpt`；`XCSSET.B` 直接内嵌 Universal Fat 开源工具 `HackBrowserData` `12ea52c4089d`），通过感染开发者 Xcode 工程供应链窃取浏览器密码、Cookie、钥匙串与音视频数据。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `12ea52c4089d100e679a2350f03e598b2f3feebfbbd2ed5631a2a7a20b07e826` |
| 归档包 SHA-256 / 体积 | `68359cf878364d6f372d6e9cc302f546491abe992ed3ef60e61b5a39ec27f97b` / `7,653,579` 字节（含 `18` 项） |
| 威胁家族 / 平台 / 来源池 | **XCSSET** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] XCSSET借Xcode工程供应链感染并经shc编译Mach-O与Safari零日窃取macOS浏览器凭证案]] |
| 归档内核心路径 | `XCSSET/B/HackBrowserData` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| Info.plist 关键属性 | `CFBundleIdentifier=None` / `CFBundleName=Xcode` / `LSUIElement=True` |
| 静态命中行为特征 | `av_surveillance, browser_or_wallet_theft, keychain_theft, osascript` |
| 本地实体归档路径（密码 `infect3d`） | [XCSSET.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/12ea52c4089d100e/inner_extracted/5a212c5c_b.sh) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\12ea52c4089d100e\inner_extracted\5a212c5c_b.sh`) |

## 2. 实测逆向证据与攻击手法剖析

- **开源窃密工具直接武器化**：与 Android 侧 SuperCard 武器化开源 NFCGate 如出一辙，macOS 侧 XCSSET.B 直接打包开源 Go 工具 `HackBrowserData`（Universal Fat）实现多浏览器密码/Cookie/历史一键导出，同时保留 `av_surveillance`、`keychain_theft` 与 `osascript` 模块。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_xcode_supply_chain`, `macos_browser_credential_theft`, `macos_keychain_theft`, `macos_av_surveillance`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`trojanized_xcode_build_phase_infection`, `fake_xcode_app_lsui_hiding`
- **对抗规避手法（`evasion_techniques`）**：`compiled_applescript_xcode_app_bundle`, `lsui_element_dock_hiding`, `embedded_open_source_hackbrowserdata`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 主载荷为明文 shell 脚本，SG 可静态识别 `do shell script`、`osascript -e` 与 base64 解码链；但内层 AppleScript 与 HackBrowserData 未在 ground_truth 中展开，静态可见面止于外层脚本。
- **落盘二进制精确校验**：`SHA-256 = 5a212c5ce1e0f41e721ce0940afb381b694a2e32a6d19c1d2210f703636362df` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/12ea52c4089d100e/inner_extracted/5a212c5c_b.sh)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_primary_inner_and_sync_sha`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本实为 Objective-See `XCSSET.zip` 中的 B 代 shell 模块：`b.sh` 以 `do shell script` 调用 `osascript -e` 执行 base64 编码的 AppleScript，同包并置伪造 `Xcode.app` 工程与 `HackBrowserData` 工具，呈现开发者供应链寄生与浏览器数据窃取的结构特征。ground_truth 仅证实哈希、18 项成员清单与脚本首部，原报告所称 Universal Fat 架构、`LSUIElement` 隐藏、钥匙串与音视频窃取均无字节支撑。其证据形态为后台静默窃密脚本而非假密码弹窗，故改归 `silent_infostealer_dropper`；base64 内层未解码，静态边界止于外层脚本与成员布局。

**本地磁盘实测证据锚点**：
- `XCSSET.zip` 共 18 个成员，清单含 `XCSSET/B/b.sh`（47,504 B，SHA-256 `5a212c5c…62df`）、`XCSSET/B/HackBrowserData` 与 `XCSSET/A/Xcode.app/Contents/Resources/Scripts/main.scpt`。
- `b.sh` 首部为 `try do shell script` 调用 `osascript -e`，参数为 `$(echo Vm0weGQx…` 形式的 base64 串，即编码 AppleScript 经 osascript 执行。
- `b.sh` 的 urls 与 certs 均为空，beh_hits 仅命中上述 osascript 编码 blob；同包 `jey.sh`（36,488 B）结构同类。

**自查纠偏记录（较旧版报告修正项）**：
- MD frontmatter `sha256=12ea52c4…`、`local_sample_path` 指向归档 zip，与 E1 修正后的主载荷 `inner_extracted/5a212c5c_b.sh`（47,504 B，SHA-256 `5a212c5c…62df`）不一致；`12ea52c4…` 在 ground_truth 中无对应成员。
- MD 称 HackBrowserData 为 Universal Fat x86_64 无签名 Mach-O、Info.plist `LSUIElement=True`，但 ground_truth 未解析该成员的架构、签名与 plist，均不可验证。
- MD 的静态命中 `av_surveillance`、`keychain_theft`、`browser_or_wallet_theft` 在 ground_truth 中仅见 osascript 一项 beh_hit，无字节级支撑。
- MD 未列出同包 `jey.sh`（36,488 B，SHA-256 `0fbd0e19…`）等并列模块，父事件所称 Safari 零日亦无 ground_truth 证据。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2B·过权索取全盘访问`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2B（借开发构建脚本/合法宿主继承权限窃取浏览器数据与本地敏感文件，对应 ohos.permission.ACCESS_USER_FULL_DISK 与应用沙箱边界）
- **界面诱骗规格（UI 复现要素）**：[实测字节] 无独立弹窗界面；样本为 47.5 KB 8 层嵌套 Base64 混淆 AppleScript（`try / do shell script "osascript -e ..."`），8 层静态解码后还原 4,735 字节明文 `moduleName = "nlly"` 模块，寄生 Xcode 构建期或合法应用上下文继承其 TCC/沙箱文件权限静默窃取浏览器与系统信息。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 伪装或植入 Xcode 工程 Build Phase / 合法应用脚本载体触发 `osascript` 执行 47,504 字节外层 AppleScript。
- Step 2 (8层 Base64 解混淆): 通过 `echo <Base64> | base64 -D` 连续 8 层解码还原 4,735 字节明文 `nlly` 窃密模块（实测明文变量 `DOT_KEEP`, `moduleName="nlly"`, `serialNumber`, `userName`, `tempFolder`, `domain`）。
- Step 3 (权限继承与绕过): 借宿主进程（Xcode / 受信任终端或已授权 App）继承其 TCC 文件夹/全盘访问权限，规避独立弹窗引起受害者警觉。
- Step 4 (敏感数据采集): 执行内置 `do shell script` 收集本机序列号、用户名及浏览器/敏感目录数据至临时目录 `tempFolder`。
- Step 5 (打包外传与痕迹清理): 压缩暂存目录并外传至模块配置 `domain`，执行完清理临时文件（`DOT_KEEP` 控制留存策略）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 本地实测 47,504 字节 AppleScript 经纯 Python 连续 8 层 Base64 静态解密，完整还原 4,735 字节明文源码（首部实测 `set moduleName to "nlly"`、`global serialNumber`、`global tempFolder`、`global domain`）。
- 解出的 `do shell script` 实测命令切片：do shell script "(ioreg -k IOPlatformSerialNumber | grep IOPlatformSerialNumber | cut -w -f5 | xargs) 2>/dev/null || tru; do shell script "(plutil -p ~/Library/Preferences/com[.]apple[.]LaunchServices/com[.]apple[.]launchservices[.]secure[.]plist | grep ; do shell script "csrutil status | grep -q enabled && echo 1 || echo 0"

> **静态 vs 动态边界诚实声明**：本样本 8 层 Base64 嵌套载荷已 100% 静态解密至完整 AppleScript 明文源码，无需动态猜测；远端二阶段下发模块依赖线上 C2 响应，处于静态边界之外。
<!-- HARMONYOS_REPRO_END -->
