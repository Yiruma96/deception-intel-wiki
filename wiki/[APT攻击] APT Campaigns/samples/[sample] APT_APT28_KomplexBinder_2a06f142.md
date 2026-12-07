---
title: "[sample] APT_APT28_KomplexBinder_2a06f142（APT28 macOS首阶段PDF捆绑加载器Komplex与LaunchAgents持久驻留）"
category: APT攻击
platform: macOS
family: OSX.Komplex
sha256: 2a06f142d87bd9b66621a30088683d6fcec019ba5cc9e5793e54f8d920ab0134
archive_sha256: 015b4b893074795d80a713733068c38dc2f4c22e3e931457f7e6e0556fdca755
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2a06f142d87bd9b6\\inner_extracted\\2a06f142_binder"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Komplex.zip"
attack_surface: ["macos_apt_first_stage_binder", "launchagent_persistence"]
coercion_mechanisms: ["payload_binding_decoy_lure"]
evasion_techniques: ["apple_update_plist_masquerade", "launchagent_persistence", "embedded_shell_script"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, OSX.Komplex]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5 系统马甲/隐身延迟突袭：在鸿蒙 PC 上把持久化组件的包名和进程名伪装成系统更新组件，并延迟拉起（macOS 的 apple_update.plist 对应鸿蒙的系统更新类包名）；可选叠加黑2B ACCESS_USER_FULL_DISK，演示后续文档搜集"
---
# [sample] APT_APT28_KomplexBinder_2a06f142（APT28 macOS首阶段PDF捆绑加载器Komplex与LaunchAgents持久驻留）

> **一句话核心结论**：真实 Objective-See `Komplex.zip` 实测 APT28 macOS 捆绑器 `binder`（`2a06f142d87b`，1.29 MB），与 Wave 12 剖析的 `XAgent` 组成完整 APT28 macOS 杀伤链——打开真实航天规划 PDF 掩护的同时在后台释放持久后门。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `2a06f142d87bd9b66621a30088683d6fcec019ba5cc9e5793e54f8d920ab0134` |
| 归档包 SHA-256 / 体积 | `015b4b893074795d80a713733068c38dc2f4c22e3e931457f7e6e0556fdca755` / `1,291,257` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.Komplex** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |
| 归档内核心路径 | `Komplex/binder` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `browser_or_wallet_theft, launchd_persist` |
| 本地实体归档路径（密码 `infect3d`） | [Komplex.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2a06f142d87bd9b6/inner_extracted/2a06f142_binder) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2a06f142d87bd9b6\inner_extracted\2a06f142_binder`) |

## 2. 实测逆向证据与攻击手法剖析

- **APT28 双阶段链条补全**：无签名 x86_64 Mach-O 链接 `IOKit`/`CoreFoundation`，静态命中 `launchd_persist` 与 `browser_or_wallet_theft`，负责在展示正常诱饵 PDF 的掩护下完成初始落地与持久化。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_pdf_app`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`aerospace_pdf_decoy_double_click_lure`
- **对抗规避手法（`evasion_techniques`）**：`embedded_decoy_pdf_display`, `launchd_persistence`, `browser_and_system_recon`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为无证书的 64 位 Mach-O，但含明文 /bin/sh 脚本与 launchd 持久化字符串，静态字符串/规则层可诚实命中，不属于全加密不透明二进制。
- **落盘二进制精确校验**：`SHA-256 = 2a06f142d87bd9b66621a30088683d6fcec019ba5cc9e5793e54f8d920ab0134` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2a06f142d87bd9b6/inner_extracted/2a06f142_binder)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：实测确认该样本为 APT28 Komplex 套装中的首阶段捆绑器 binder：无签名 x86_64 Mach-O，内嵌 shell 脚本通过 com.apple.updates.plist 伪装名完成 LaunchAgent 持久化，字符串含 google[.]com、iec[.]ch 等探测/主题线索。同包另有未展开的 kextd（89,116 字节）与 readme.txt，构成待补证的第二组件。原报告中的浏览器/钱包窃取、航天 PDF 诱饵、IOKit/CoreFoundation 链接、TCC/钥匙串特征及归档哈希体积均无法由 ground_truth 复核，需按实测证据重写。SG 静态层可基于明文持久化脚本串诚实保留，但检测面不应夸大至未验证的凭据窃取能力。

**本地磁盘实测证据锚点**：
- 实测落盘为无代码签名证书的 64 位 Mach-O（magic cffaedfe，CPUTYPE 0x01000007 即 x86_64），SHA-256 2a06f142…；同 ZIP 解包含 Komplex/binder（1,766,908 字节）、Komplex/kextd（227b7fe4…，89,116 字节）与 Komplex/readme.txt 三个成员。
- binder 字符串含内嵌脚本：`mkdir -p ~/Library/LaunchAgents/ &> /dev/null`、`cp /Users/Shared/com[.]apple[.]updates[.]plist $HOME/Library/LaunchAgents/` 与 `launchctl load -w ~/Library/LaunchAgents/com[.]apple[.]updates[.]plist`，即以 Apple 更新同名 plist 伪装实现 LaunchAgent 持久化。
- 字符串仅见 hxxp://www[.]google[.]com、hxxp://www[.]iec[.]ch 与 Apple plist DTD 地址（hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd），未见 PDF 诱饵或凭据窃取相关字串，`bin_certs` 为空。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称静态命中 browser_or_wallet_theft，但 ground_truth 行为串仅含 launchd 持久化与内嵌 shell 脚本，无任何浏览器/钱包凭据窃取证据。
- 原报告称内置航天规划 PDF 诱饵并链接 IOKit/CoreFoundation，然而解包成员仅有 Komplex/binder、Komplex/kextd、readme.txt，无 PDF 文件，亦无 IOKit/CoreFoundation 链接证据。
- 原报告「一句话结论」称核心载荷约 1.29 MB，与实测 binder 1,766,908 字节不符；归档 SHA-256 015b4b…/1,291,257 字节在 ground_truth 中无对应事实，无法复核；且 local_sample_path 仍指向 Komplex.zip，与实测哈希主体（解包内 binder）不一致。
- 原报告遗漏同包第二 Mach-O 组件 Komplex/kextd（227b7fe4…，89,116 字节）与 readme.txt，双组件链条未展开。
- 原报告 SG 层「直接命中」所引用的 TCC/钥匙串/钱包/UPX 特征在实测字符串与证书字段中均不存在，属未验证推断。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5 系统马甲/隐身延迟突袭：在鸿蒙 PC 上把持久化组件的包名和进程名伪装成系统更新组件，并延迟拉起（macOS 的 apple_update.plist 对应鸿蒙的系统更新类包名）；可选叠加黑2B ACCESS_USER_FULL_DISK，演示后续文档搜集
- **界面诱骗规格（UI 复现要素）**：没有自绘弹窗；入口是 PDF 捆绑诱饵：用户双击后，系统预览会全屏打开诱饵 PDF，恶意 .app 在后台执行，前台只看到文档阅读界面，没有按钮。[静态边界] deep_gt 的 high_value_strings/urls 为空，诱饵标题、文件名与图标资源均无明文；[同族参考] 按 APT28 定向人群（外交/社会活动人士）拟定地缘政治主题 PDF，图标伪装为 PDF/文档图标

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 通过鱼叉邮件或定向链接投递捆绑包（ZIP/DMG 内含恶意 .app 与诱饵 PDF），用户双击后同时打开 PDF 并执行载荷（payload_binding_decoy_lure）。[同族参考] 邮件正文静态不可见
- Step 2 (身份伪装/绕过): Mach-O 未签名也未公证（signed=false、无 signing_id/entitlements），首次运行依赖用户右键打开绕过 Gatekeeper；持久化 plist 以 apple_update 命名冒充 Apple 系统更新（该命名来自 MD/同族报告，deep_gt 无字符串）
- Step 3 (诱骗界面与交互): 前台仅展示诱饵 PDF，无安全警告与按钮；恶意逻辑静默释放并执行第二阶段，用户无感知
- Step 4 (关键系统API/命令调用): 通过 NSTask 与 system() 创建子进程，执行内嵌 shell 脚本，dlopen 动态加载后续模块；脚本明文未在静态提取中出现
- Step 5 (窃密/持久化/外传): 写入 ~/Library/LaunchAgents/apple_update.plist 实现登录自启并定时回连下载 Komplex 后续载荷；C2 与 plist 内容静态不可见

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 导入符号 _OBJC_CLASS_$_NSTask（子进程创建）
- 导入符号 _system 与 _dlopen（命令执行与运行时动态加载）
- code_sig.signed=false，signing_id 为空、entitlements/certs 为空（未签名未公证）
- 框架 CoreFoundation/Foundation/libobjc.A，x86_64、ncmds=17、sym_count=484

> **静态 vs 动态边界诚实声明**：进程执行/动态加载能力与未签名状态由 Mach-O 符号表及签名结构直接证实；内嵌 shell 脚本、LaunchAgent plist 明文、诱饵 PDF 原文与 C2 因 high_value_strings/urls 为空无法静态还原，均标注同族参考（Komplex 档案 archive_name_match；Unit42 报告 hxxp://researchcenter[.]paloaltonetworks[.]com/2016/09/unit42-sofacys-komplex-os-x-trojan/）。
<!-- HARMONYOS_REPRO_END -->
