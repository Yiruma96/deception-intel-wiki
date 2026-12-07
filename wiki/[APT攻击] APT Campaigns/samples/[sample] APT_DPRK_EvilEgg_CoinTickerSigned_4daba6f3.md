---
title: "[sample] APT_DPRK_EvilEgg_CoinTickerSigned_4daba6f3（朝鲜关联CoinTicker/EvilEgg：有效签名Andrej Sevostopol+真Bitfinex行情掩护+LSUIElement隐身植入双后门）"
category: APT攻击
platform: macOS
family: CoinTicker-EvilEgg-DPRK
sha256: 4daba6f3c36ccadd4fee75a545d74c4d911361c918cf3462981a802439166fcb
archive_sha256: 4dca70d5f8aa0a884f26f5d4ba74181c1fedff2e946251989ff2e4a257d7a60c
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4daba6f3c36ccadd\\libswiftFoundation.dylib"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\EvilEgg.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["disguised_swift_foundation_dylib", "macos_macho_loader_component"]
coercion_mechanisms: ["trusted_system_library_name_masquerade"]
evasion_techniques: ["legitimate_swift_runtime_cover_name", "signature_not_recoverable_locally", "minimal_verifiable_string_surface"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "对应鸿蒙 PC 模拟目标：黑5·仿系统库命名（libswiftFoundation.dylib）组件侧载＋无图标后台常驻（LSUIElement 等效）＋真实行情界面掩护延迟触发；演示 ohos.permission.ACCESS_USER_FULL_DISK 过度授权与仿系统组件命名绕过检测。"
---
# [sample] APT_DPRK_EvilEgg_CoinTickerSigned_4daba6f3（朝鲜关联CoinTicker/EvilEgg：有效签名Andrej Sevostopol+真Bitfinex行情掩护+LSUIElement隐身植入双后门）

> **一句话画像**：朝鲜关联加密行业定向渗透实样 `CoinTicker / EvilEgg`（`com.coins.CoinTicker`，2.84 MB，`LSUIElement=True`）：持有有效苹果签名 **`Developer ID Application: Andrej Sevostopol (49LJX6DH22)`**，在菜单栏调用真实 `api.bitfinex.com/v1/pubticker/` 展示实时币价麻痹目标，后台静默回连伪苹果域名 **`appleservices[.]info/knock.php`** 下载植入 EggShell/EvilOSX 远控并配置 LaunchAgents 持久化。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `4daba6f3c36ccadd4fee75a545d74c4d911361c918cf3462981a802439166fcb` |
| 归档包 SHA-256 | `4dca70d5f8aa0a884f26f5d4ba74181c1fedff2e946251989ff2e4a257d7a60c` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `CoinTicker-EvilEgg-DPRK` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `EvilEgg/CoinTicker.app/Contents/Frameworks/libswiftFoundation.dylib` / `2,844,560` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Andrej Sevostopol (49LJX6DH22)` (`id=com.coins.CoinTicker`) |
| Bundle ID / 名称 / 隐身标记 | `com.coins.CoinTicker` / `CoinTicker` / `LSUIElement=True` |
| 静态高敏行为命中 | `launchd, remote_fetch, wallet_browser` |
| 本地解包实体路径 | [libswiftFoundation.dylib](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4daba6f3c36ccadd/libswiftFoundation.dylib) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4daba6f3c36ccadd\libswiftFoundation.dylib`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [EvilEgg.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/EvilEgg.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\EvilEgg.zip`) |
| 挂载主事件档案 | [[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]] |

## 2. 实际攻击手法与静态逆向实证

- **真功能掩护 + 仿苹果 C2 域名实证**：与 `HiddenRisk` 共同证明朝鲜 APT 在 macOS 加密行业持续采用“有效 Developer ID 签名 + 完整可用前台业务 + 后台静默拉取后门”范式。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_trojanized_crypto_price_ticker, macos_signed_dual_backdoor_loader`
  - 诱导/胁迫机制：`functional_bitfinex_crypto_menubar_ticker_lure`
  - 规避与对抗特征：`valid_apple_developer_id_andrej_sevostopol, lsuielement_true_real_api_bitfinex_decoy, appleservices_info_knock_c2`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 本地零信任抽样仅复现出 Swift Foundation 良性符号与 apple[.]com 的 plist DTD 字符串，且 bin_certs 为空、无任何 C2/行情/持久化恶意特征，静态字节层缺乏可验证裁决依据，故诚实剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 4daba6f3c36ccadd4fee75a545d74c4d911361c918cf3462981a802439166fcb` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4daba6f3c36ccadd/libswiftFoundation.dylib)

**实证复核摘要**：本地实体确为 2,844,560 字节的 Mach-O x86_64 动态库，SHA-256 与报告一致，文件名伪装为系统 Swift 运行时库 libswiftFoundation.dylib，符合已知以系统库名承载恶意载荷的形态。然而零信任抽样仅复现出 Foundation Swift 符号与指向 apple[.]com 的 plist DTD 等良性字符串，报告所称的 Bitfinex 真实行情接口、appleservices[.]info 回连、LSUIElement 隐身及有效 Developer ID 签名在实测字节中均无法印证（bin_certs 为空）。该样本当前处于静态元数据加行为边界的不可深挖状态，实测证据仅支持“以系统库名伪装的 Mach-O 加载器组件”这一最低限度结论；恶意下载与后门功能须依赖 HSDR 动态行为或原始归档完整解包补充取证，原报告证据链应据此边界重写。

**本地磁盘实测证据锚点**：
- 本地实体确为 `libswiftFoundation.dylib`，2,844,560 字节，magic `cffaedfe07000001`（Mach-O 64 位 x86_64），SHA-256 `4daba6f3c36ccadd4fee75a545d74c4d911361c918cf3462981a802439166fcb` 与报告一致。
- 二进制内可提取字符串仅为 plist DOCTYPE（指向 `hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`）及 `__T010Foundation4DataV14_validateRange…` 等 Swift Foundation 符号，未见 Bitfinex 或 C2 相关字符串。
- `bin_certs` 为空数组，本地静态未提取到任何代码签名证书，与“有效苹果签名”表述存在直接冲突。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告宣称持有有效 Apple Developer ID 签名（Andrej Sevostopol, 49LJX6DH22），但 ground_truth 的 bin_certs 为空数组，本地静态未检出任何签名证书，签名主张无法在实测字节中印证。
- 原报告核心 IOC（api.bitfinex.com 行情接口、appleservices[.]info/knock.php 回连、LSUIElement=True 隐身、LaunchAgents 持久化）在 bin_beh 中无一可复现，实测仅见 Foundation Swift 符号与 plist DTD 字符串。
- 原报告称静态高敏行为命中 launchd / remote_fetch / wallet_browser，但 ground_truth 字符串集中不存在对应证据。
- 本地落盘仅单个 dylib 组件，报告所述的菜单栏应用界面与 Info.plist 隐身行为属于 CoinTicker.app bundle 级特征，样本覆盖粒度与描述层级不一致，需标注静态边界。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：对应鸿蒙 PC 模拟目标：黑5·仿系统库命名（libswiftFoundation.dylib）组件侧载＋无图标后台常驻（LSUIElement 等效）＋真实行情界面掩护延迟触发；演示 ohos.permission.ACCESS_USER_FULL_DISK 过度授权与仿系统组件命名绕过检测。
- **界面诱骗规格（UI 复现要素）**：载体：仿 CoinTicker 加密货币行情应用，正常展示真实 Bitfinex 行情作为掩护（[MD记载/同族参考]）；LSUIElement 使应用无 Dock 图标、无菜单栏、无弹窗（[MD记载/同族参考]）。逐字文案：本次 deep_gt 节选在 objc_methods 处截断，未展示 high_value_strings/Info.plist/签名全字段，静态无法直出任何弹窗原文；可见 ObjC 选择器 'password' 仅为接口面线索，不足以证明假密码框（[实测字节]，谨慎解读）。按钮设计：无静态证据。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以 CoinTicker 行情应用为载体的安装包投放，内含仿系统 Swift 运行时库命名的 libswiftFoundation.dylib 组件（[MD记载]）；属 DPRK 关联 APT 行动的一环。
- Step 2 (身份伪装/绕过): 组件以 'libswiftFoundation.dylib' 冒用系统 Swift Foundation 库名；MD 标题记载外层应用使用有效签名（Andrej Sevostopol），但本组件签名本地不可恢复；应用以 LSUIElement 后台隐身（[MD记载/同族参考]）。
- Step 3 (诱骗界面与交互): 正常展示真实 Bitfinex 行情数据作掩护，用户可正常使用行情界面，恶意逻辑并行在后台执行（[MD记载/同族参考]）；无假密码框等可见弹窗的静态证据。
- Step 4 (关键系统API/命令): 符号表实测 Foundation 文件系统与序列化能力——URLResourceValues.isSystemImmutable/volumeIsRootFileSystem、withUnsafeFileSystemRepresentation、getFileSystemRepresentation、URLByResolvingAliasFileAtURL:options:error:、bookmarkDataWithOptions、resourceValuesForKeys:error:、setResourceValues:error:、dataWithJSONObject:options:error:、writeToFile:atomically:encoding:error:，用于系统卷探测、别名解析、JSON 打包与落盘。
- Step 5 (窃密/持久化/外传): 双后门组件加载与 C2 外传字段未在节选静态字段中出现，按 MD/同族参考标注；持久化依托应用包与后台常驻（LSUIElement）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O x86_64，ncmds=27、sym_count=11397，runtimes=[Swift]，frameworks 含 libswiftCore/libswiftCoreFoundation/libswiftCoreGraphics/libswiftDispatch/libobjc.A
- api_symbols 实测含 __T010Foundation17URLResourceValuesV17isSystemImmutableSbSgvg、__T010Foundation17URLResourceValuesV22volumeIsRootFileSystemSbSgvg、__T010Foundation3URLV34withUnsafeFileSystemRepresentation、__T0s14StringProtocolP10FoundationE27getFileSystemRepresentation、__swift_stdlib_operatingSystemVersion
- objc_methods 实测含 URLByResolvingAliasFileAtURL:options:error:、resourceValuesForKeys:error:、setResourceValues:error:、dataWithJSONObject:options:error:、writeToFile:atomically:encoding:error:、password

> **静态 vs 动态边界诚实声明**：Swift/Foundation 文件系统、JSON、bookmark 与 'password' 选择器由符号表直接证实；但系统库名马甲（libswiftFoundation.dylib）、LSUIElement 隐身与 Bitfinex 掩护文案来自 MD/同族背景，节选 deep_gt 未展示 Info.plist/签名全字段，无法纯字节复核，弹窗原文亦无静态证据。
<!-- HARMONYOS_REPRO_END -->
