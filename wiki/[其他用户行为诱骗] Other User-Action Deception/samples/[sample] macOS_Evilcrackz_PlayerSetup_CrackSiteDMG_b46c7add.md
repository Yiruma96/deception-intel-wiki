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
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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
