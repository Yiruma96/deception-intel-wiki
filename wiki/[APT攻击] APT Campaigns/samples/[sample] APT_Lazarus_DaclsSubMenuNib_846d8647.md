---
title: "[sample] APT_Lazarus_DaclsSubMenuNib_846d8647（朝鲜Lazarus重打包TinkaOTP将跨平台后门藏于界面资源SubMenu.nib）"
category: APT攻击
platform: macOS
family: Dacls
sha256: 899e66ede95686a06394f707dd09b7c29af68f95d22136f0a023bfd01390ad53
archive_sha256: c4833f2df029efe1a93aa82860c1e927a613282455f58e363143fdda85ff2acd
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\846d8647d27a0d72\\inner_extracted\\899e66ed_TinkaOTP.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Dacls.zip"
attack_surface: ["macos_trojanized_2fa_app_dmg", "apt_modular_rat_implant"]
coercion_mechanisms: ["fake_tinkaotp_authenticator_lure"]
evasion_techniques: ["compressed_dmg_payload_opacity", "nib_extension_filename_disguise"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, Dacls]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "仿冒 2FA 应用侧载安装型：在鸿蒙 PC 上复刻“仿冒 TinkaOTP 安装包（带背景图拖拽安装界面）→ 正常 OTP 功能掩护 → 界面资源暗藏后门载荷 → 远程控制/插件下发”链路；用包名/图标冒充正版应用，观察用户忽略风险提示安装后的账号失陷路径"
---
# [sample] APT_Lazarus_DaclsSubMenuNib_846d8647（朝鲜Lazarus重打包TinkaOTP将跨平台后门藏于界面资源SubMenu.nib）

> **一句话核心结论**：真实 Objective-See `Dacls.zip` 实测样本（`SubMenu.nib`，`846d8647d27a`，6.7 MB 归档），朝鲜 Lazarus 将开源两步验证器重打包为 `TinkaOTP` 并把核心 x86_64 C++ 远控二进制伪装成 macOS 界面布局文件 `SubMenu.nib` 躲避粗放扫描。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `846d8647d27a0d729df40b13a644f3bffdc95f6d0e600f2195c85628d59f1dc6` |
| 归档包 SHA-256 / 体积 | `c4833f2df029efe1a93aa82860c1e927a613282455f58e363143fdda85ff2acd` / `6,708,413` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **Dacls** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]] |
| 归档内核心路径 | `Dacls/SubMenu.nib` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `launchd_persist` |
| 本地实体归档路径（密码 `infect3d`） | [Dacls.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/846d8647d27a0d72/inner_extracted/899e66ed_TinkaOTP.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\846d8647d27a0d72\inner_extracted\899e66ed_TinkaOTP.dmg`) |

## 2. 实测逆向证据与攻击手法剖析

- **UI 布局文件后缀伪装原生后门**：名为 `SubMenu.nib` 实为标准 x86_64 Mach-O 可执行文件，命中 `launchd_persist` 并含密码处理与模块化远控插件加载逻辑。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_2fa_app`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_tinkaotp_2fa_authenticator_dmg_lure`
- **对抗规避手法（`evasion_techniques`）**：`nib_ui_resource_macho_disguise`, `launchd_persistence`, `cross_platform_modular_rat`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 本地主载荷为 zlib 压缩且未解包的 DMG（文件头 magic 7801edd0），既无 Mach-O 结构，也无签名链和明文行为字符串，SG 静态层缺少可核验的对象，因此剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 899e66ede95686a06394f707dd09b7c29af68f95d22136f0a023bfd01390ad53` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/846d8647d27a0d72/inner_extracted/899e66ed_TinkaOTP.dmg)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_primary_inner_and_sync_sha`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本样本实为 Objective-See 公开归档 Dacls.zip 的内层主载荷 TinkaOTP[.]dmg（6,462,928 字节，SHA-256 899e66ed…ad53），文件头 7801edd0 显示它是 zlib 压缩的 UDIF 磁盘映像，当前未解包也未挂载，静态可核验范围仅限容器元数据与归档内的 readme。原报告称 SubMenu.nib 为 x86_64 Mach-O、命中 launchd_persist，且包含密码处理与模块化远控加载逻辑，但这些结论在 ground_truth 中没有对应的字节证据（该成员未被解析），应降级为待复核假设。readme.txt 明文标注 DACLS writeup 与 VirusTotal 链接，可确认它与 Lazarus/Dacls 跨平台 RAT 家族的研究归档有关。静态分析边界应如实记为不透明压缩 DMG 的行为观测边界；SG 层缺少签名链与明文行为字符串支撑，只保留 HSDR 与 3B-Agent。

**本地磁盘实测证据锚点**：
- 本地落盘的 899e66ed_TinkaOTP[.]dmg 实测为 6,462,928 字节，SHA-256 为 899e66ede95686a06394f707dd09b7c29af68f95d22136f0a023bfd01390ad53，文件头 magic 7801edd0 为 zlib 压缩流标识；未检出 Mach-O、PE、脚本特征，也无 URL、证书或行为命中，说明 DMG 尚未解包。
- 外层归档 Dacls.zip（MD 标注密码 infect3d）解包后共 3 个成员：Dacls/SubMenu.nib、Dacls/TinkaOTP.dmg、Dacls/readme.txt。
- Dacls/readme.txt 为 331 字节（magic 为 DACL），明文标注 DACLS writeup(s)，并引用 hxxps://objective-see[.]com/blog/blog_0x57[.]html 以及两条 hxxps://www[.]virustotal[.]com/gui/file/…（分别对应 899e66ed… 与 846d8647…）检测链接。

**自查纠偏记录（较旧版报告修正项）**：
- 主载荷哈希的取值不一致：MD 标题与 frontmatter 仍以 846d8647…f1dc6（Dacls/SubMenu.nib）作为主 SHA，而 E1 修正与本地实测都指向内层 TinkaOTP.dmg（899e66ed…ad53）；同时 local_sample_path 仍停留在 Dacls.zip，未同步到新的落盘路径。
- MD 断言 SubMenu.nib 为标准 x86_64 Mach-O，命中 launchd_persist，并包含密码处理与模块化远控插件加载逻辑；但 ground_truth 的 top_payloads 只解析了 DMG 与 readme.txt，SubMenu.nib 本身没有字节级证据，且 DMG 未解包，上述逆向结论无法复核。
- MD 把 SG 列为可解层（solvable_layers 含 SG，覆盖判断为直接命中），但本地只有不透明的压缩 DMG 元数据，没有签名链或明文行为字符串，因此 SG 口径失实。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`rat_loader_dropper`）
- **对应鸿蒙 PC 模拟目标**：仿冒 2FA 应用侧载安装型：在鸿蒙 PC 上复刻“仿冒 TinkaOTP 安装包（带背景图拖拽安装界面）→ 正常 OTP 功能掩护 → 界面资源暗藏后门载荷 → 远程控制/插件下发”链路；用包名/图标冒充正版应用，观察用户忽略风险提示安装后的账号失陷路径
- **界面诱骗规格（UI 复现要素）**：窗口载体：DMG 挂载后的 Finder 拖拽安装窗口，含自定义背景图[实测 has_bg_image=true]；应用名/图标冒充正版双因素认证工具 TinkaOTP（MD 仿冒诱饵）；安装后 App 保留完整 OTP 验证码功能以掩护，真实载荷隐藏在名为 SubMenu.nib 的界面资源中（nib 后缀伪装）[MD]。无密码框文案的静态证据。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 通过钓鱼站点/直链分发恶意 TinkaOTP.dmg（6.4MB），诱导用户下载并挂载。
- Step 2 (身份伪装/绕过): DMG 含自定义背景图与拖拽安装布局，外观与正版 2FA 工具一致；内部打包 com.apple.dt.runtime.swiftCore 等 Swift 运行时 bundle 以营造正常运行环境；载荷以 .nib 扩展名伪装隐藏 [MD].
- Step 3 (诱骗界面与交互): 用户拖入 Applications 正常安装并使用 TinkaOTP 生成验证码，界面资源 SubMenu.nib 被 Lazarus 用作载荷容器，功能正常以降低怀疑。
- Step 4 (关键系统API/命令调用): 内层 x86_64 Mach-O（sym_count=33720）为 Swift 运行时库（Swift stdlib 符号与 CoreFoundation/Foundation/libobjc 依赖）；真实 Dacls 模块化 RAT 从 nib 资源解密加载（静态未解出；[同族参考] Dacls 采用插件式模块下发）。
- Step 5 (窃密/持久化/外传): Dacls 接收 C2 指令执行文件窃取、命令执行与插件加载 [同族动态行为参考·Lazarus Dacls 公开分析]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG status=ok、decompressed_bytes=15,009,792、has_bg_image=true（自定义安装背景图）
- 内层 plists：com.apple.dt.runtime.swiftCore / swiftCoreFoundation / swiftCoreGraphics / swiftDarwin（LSUIElement=false，无 usage_descs）
- inner_machos x86_64 sym_count=33720，含 _$ss27SystemRandomNumberGeneratorV* 等 Swift 运行时符号及 CoreFoundation/Foundation/libobjc 依赖
- MD 元数据：载荷藏于界面资源 SubMenu.nib（evasion_techniques: nib_extension_filename_disguise），仿冒 TinkaOTP 诱饵

> **静态 vs 动态边界诚实声明**：DMG 结构、背景图、Swift 运行时 plist 与框架依赖为本次解包直出实证；真正的 Dacls 主载荷位于伪装成 .nib 的资源内、本次静态提取未能解出，模块化 RAT 的交互与外传链以 [同族动态行为参考] 补齐。
<!-- HARMONYOS_REPRO_END -->
