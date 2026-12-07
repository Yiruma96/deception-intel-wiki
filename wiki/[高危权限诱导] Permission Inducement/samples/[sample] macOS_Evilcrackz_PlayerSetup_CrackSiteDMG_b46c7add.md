---
title: "[sample] macOS_Evilcrackz_PlayerSetup_CrackSiteDMG_b46c7add（盗版破解站Evilcrackz投毒PlayerSetup.dmg实样：418KB伪媒体播放器镜像诱导绕过拦截装马）"
category: 高危权限诱导
platform: macOS
family: Evilcrackz-DMG
sha256: b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed
archive_sha256: d5a01be3a363465eba1329edc7bf87fe290625980e52bb1ad15b3df57fee01e5
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b46c7add864f9bc8\\b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_dmg_delivery", "embedded_macho_payload"]
coercion_mechanisms: ["pirated_software_lure"]
evasion_techniques: ["minimal_static_observables", "no_network_iocs_extracted"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "黑·Gatekeeper 等效面：鸿蒙 PC 侧载 HAP（非应用市场来源）被「纯净模式/外部来源应用安装」拦截后，由全屏背景图引导用户走『设置→安全→关闭纯净模式→仍要安装』完成侧载；建议用 Stage 背景图 + ArkUI 弹窗模拟 macOS『无法验证开发者→右键打开/仍要打开』的二次确认链路"
---
# [sample] macOS_Evilcrackz_PlayerSetup_CrackSiteDMG_b46c7add（盗版破解站Evilcrackz投毒PlayerSetup.dmg实样：418KB伪媒体播放器镜像诱导绕过拦截装马）

> **一句话画像**：通过盗版破解软件站（`Evilcrackz` / `wazusoft`）大面积分发的假播放器实样 **`PlayerSetup.dmg`**（417.9 KB 无公证 DMG）：与同期同渠道 `ViaCrackSite` 实样 `application_v1.1.dmg`（`08ff8a65`，661 KB）共同代表“盗版软件搜索下载站 → 假通用安装器 DMG → 诱骗输入管理员密码植入广告木马/窃密器”的高频长尾感染面。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `Evilcrackz-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `PlayerSetup.dmg` / `2022-10-30` / `417,884` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg, Evilcrackz, wazusoft` |
| 本地解包实体路径 | [b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b46c7add864f9bc8/b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b46c7add864f9bc8\b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.dmg`) |
| 本地加密归档包（密码 `infected`） | [b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.zip`) |
| 挂载主事件档案 | [[[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案]] |

## 2. 实际攻击手法与静态逆向实证

- **418 KB 假播放器安装镜像特征**：真实视频播放器体积远超 418 KB，此轻壳镜像专用于诱导用户跨越 Gatekeeper 后按远端策略下发二次载荷。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_pirated_crack_site_dmg, macos_fake_media_player_installer`
  - 诱导/胁迫机制：`pirated_software_player_setup_lure`
  - 规避与对抗特征：`418kb_unsigned_player_setup_dmg, crack_portal_seo_distribution_wazusoft`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截下载自盗版破解站、体积 < 1 MB 且无 Apple 公证的 `PlayerSetup.dmg`。
  - **HSDR（高敏行为识别）**：阻断未签名安装向导请求管理员权限后静默拉取并安装第三方载荷。
  - **3B-Agent**：在破解站跳转下载通用安装器时提示高危投毒风险。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 解包后 scripts、plists、certs、urls、beh_hits 均为空，仅余 1 个无行为字符串的 Mach-O，SG 静态语义层没有任何可验证输入，故剔除。
- **落盘二进制精确校验**：`SHA-256 = b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b46c7add864f9bc8/b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed.dmg)

**实证复核摘要**：该样本为 417,884 字节的 macOS DMG，解包成功并析出单个 Mach-O，但脚本、plist、证书、URL 与行为字符串全部为空，静态可观测面仅到 DMG→Mach-O 这一层。原报告所称“伪媒体播放器安装器、诱导管理员密码、绕过拦截”在该取证 JSON 中没有任何字节或 UI 资源支撑，Evilcrackz/wazusoft 渠道亦无法复核。故只能剔除 SG、保留 HSDR 与 3B-Agent，并将分析深度限定为不透明二进制行为边界；其真实诱骗形态（是否含假密码弹窗/登录框）与载荷性质需动态执行或更深层解包确认，当前字节既不能证实也不能证伪其恶意性。

**本地磁盘实测证据锚点**：
- 磁盘实样 417,884 字节，实际 SHA-256 为 b46c7add864f9bc88b9ab1cc64fbf2ae3478fb07074619ab274b150ff479aaed，与文件名一致；文件头魔数为 78da636018054318。
- DMG 解包状态 ok，块类型为 0x2(raw)、0x80000005(zlib)、0xffffffff(终止符)，解压后总量 1,570,816 字节，析出 Mach-O 数量为 1。
- 解包取证中 scripts、plists、certs、urls、beh_hits 均为空，未提取到脚本、配置文件、证书、网络 URL 或行为字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将 SG 列入 solvable_layers，但 ground_truth 解包结果中 scripts、plists、certs、urls、beh_hits 全部为空，仅剩 1 个 Mach-O，SG 层无任何可验证的静态语义输入，应剔除。
- 原 MD 声称“伪媒体播放器安装器、诱导输入管理员密码、绕过拦截装马”，但本地解包仅见单个 Mach-O，无安装脚本、无 plist、无 UI/弹窗资源，上述诱骗与安装行为无法由字节证实。
- 原 MD 的 Evilcrackz/wazusoft 分发渠道、PlayerSetup.dmg 原始文件名、2022-10-30 捕获时间与 MalwareBazaar 标签在 ground_truth 中均无对应字段，属未获本地字节复核的外部情报。
- 原 MD 以“无代码签名/未公证”定性，但 ground_truth 的 certs 为空只说明未提取到证书，不能直接等同于签名或公证状态缺失。
- 文件头魔数为 78da636018054318，呈裸 zlib 流特征，而标准 UDIF DMG 通常以块头及尾部 koly 标识为特征；落盘文件可能是压缩包装或取证取样口径不同，需复核。
- 自动化初筛的 E2-UNEXTRACTED-DMG 与实测不符：ground_truth 显示 DMG 解包状态 ok、解压后 1,570,816 字节并析出 1 个 Mach-O。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：黑·Gatekeeper 等效面：鸿蒙 PC 侧载 HAP（非应用市场来源）被「纯净模式/外部来源应用安装」拦截后，由全屏背景图引导用户走『设置→安全→关闭纯净模式→仍要安装』完成侧载；建议用 Stage 背景图 + ArkUI 弹窗模拟 macOS『无法验证开发者→右键打开/仍要打开』的二次确认链路
- **界面诱骗规格（UI 复现要素）**：[实测字节] 载体为 DMG 卷宗（decompressed_bytes=1,570,816，has_bg_image=true，dmg.plists=[]、dmg.scripts=[]），伪媒体播放器安装包 PlayerSetup，交互全部承载在一张背景图上（典型『拖入 Applications』引导），无安装脚本、无协议文本。[实测字节] 内层 Mach-O 未签名（signed=false、adhoc=false、certs=[]、entitlements=[]），首次双击必被 Gatekeeper 拦为『无法验证开发者』。[同族参考] 背景图像素未 OCR，逐字文案不可静态还原；破解站 DMG 惯例文案为『已破解版，请右键→打开，或前往系统设置→隐私与安全性→仍要打开』，复现时按此实现背景图与按钮引导。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 来自盗版破解站 Evilcrackz 的 417,884 字节 DMG（样本 sha256 b46c7add…，归档 sha256 d5a01be3…），卷内为伪媒体播放器安装包 PlayerSetup，借『免费破解播放器』话术诱导下载。
- Step 2 (身份伪装/绕过): 内层 x86_64 Mach-O 完全未签名（signed=false、adhoc=false、无证书/Entitlements），运行必触发 Gatekeeper 拦截；攻击面不是技术绕过，而是用 DMG 背景图把人骗到『右键→打开』或『系统设置→仍要打开』。
- Step 3 (诱骗界面与交互): has_bg_image=true 且 plists/scripts 全空——没有任何安装脚本与可读文本，交互只剩背景图中的拖动箭头与说明文字，属于典型『纯图安装界面』社工。
- Step 4 (关键系统API/命令调用): 内层二进制仅 5 个符号、唯一导入 API 为 `_system`，objc_classes=[]、objc_methods=[]——极简 shell 执行型 loader，把下载/拉起后续载荷的工作交给 /bin/sh 命令行。
- Step 5 (窃密/持久化/外传): [同族动态行为参考] Evilcrackz 系破解站 DMG 在 2025–2026 被反复用于投递 AMOS/Poseidon 类 macOS 窃密木马（安装后以 osascript 弹假系统密码框、窃取钥匙串与浏览器凭据并回传 C2）；本样本静态侧 high_value_strings=[]，未提取到任何文案或 C2，此步仅作复现占位，需动态沙箱补全。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- dmg.inner_machos[0].code_sig = {signed:false, adhoc:false, certs:[], entitlements:[]}，即 DMG 内载荷为未签名未公证 Mach-O
- dmg.has_bg_image=true，decompressed_bytes=1,570,816，且 dmg.plists=[]、dmg.scripts=[]（纯背景图安装界面，无安装脚本）
- inner Mach-O 唯一 API 符号 `_system`，sym_count=5，objc_classes=[]、objc_methods=[]（极简 shell loader）
- high_value_strings=[]，urls 仅命中 `hxxp://ns[.]adobe[.]com/exif/1[.]0/`（Adobe XMP 命名空间，非 C2）

> **静态 vs 动态边界诚实声明**：未签名载荷、背景图存在性、`_system` 导入均为字节级实证；背景图内文案未 OCR、下游窃密链无任何静态明文（high_value_strings 为空），故 AMOS 类假密码框与回传环节全部标注为 [同族动态行为参考]，同事复现时需在动态侧抓取进程树与网络行为确认。
<!-- HARMONYOS_REPRO_END -->
