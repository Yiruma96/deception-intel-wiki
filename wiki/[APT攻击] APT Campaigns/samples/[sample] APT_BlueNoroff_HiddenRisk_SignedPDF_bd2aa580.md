---
title: "[sample] APT_BlueNoroff_HiddenRisk_SignedPDF_bd2aa580（朝鲜BlueNoroff 2024-2025 HiddenRisk行动：有效签名Avantis Regtech+假比特币研报.app+Google Drive真PDF掩护）"
category: APT攻击
platform: macOS
family: HiddenRisk-BlueNoroff
sha256: bd2aa5805b76f272b43a595b3d73e29d0fc4647e15e87950b8f904ea26dcf053
archive_sha256: 747b5adfc9bbbcdd46ffd214138857a63c52ffe00dbfb0eadd6e9964d715a9f6
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\bd2aa5805b76f272\\growth"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\HiddenRisk.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_macho_signed_binary", "apt_lure_payload_delivery"]
coercion_mechanisms: ["financial_research_report_lure"]
evasion_techniques: ["apple_developer_id_signature_trust_claim_unverified", "stripped_binary_no_plaintext_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框（仿 macOS 解锁/授权弹窗）；载体为伪装成加密研报阅读器的侧载 .app（可叠黑5 包名冒充与黑2B 全盘访问）"
---
# [sample] APT_BlueNoroff_HiddenRisk_SignedPDF_bd2aa580（朝鲜BlueNoroff 2024-2025 HiddenRisk行动：有效签名Avantis Regtech+假比特币研报.app+Google Drive真PDF掩护）

> **一句话画像**：SentinelOne 2024 年末披露的朝鲜 **BlueNoroff** 定向加密金融 APT 实样 **`Hidden Risk Behind New Surge of Bitcoin Price.app`**（5.33 MB，`codesign_id=Education.LessonOne`）：滥用被盗/壳公司有效苹果证书 **`Developer ID Application: Avantis Regtech Private Limited (2S8XHJ7948)`** 绕过 Gatekeeper，双击后一边从合法 Google Drive 下载展示真实加密研究 PDF 掩人耳目，一边静默回连 `matuaner[.]com/kgtjixwidu` 植入持久后门。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `bd2aa5805b76f272b43a595b3d73e29d0fc4647e15e87950b8f904ea26dcf053` |
| 归档包 SHA-256 | `747b5adfc9bbbcdd46ffd214138857a63c52ffe00dbfb0eadd6e9964d715a9f6` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `HiddenRisk-BlueNoroff` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `HiddenRisk/growth` / `5,337,372` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Avantis Regtech Private Limited (2S8XHJ7948)` (`id=Education.LessonOne`) |
| 本地解包实体路径 | [growth](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bd2aa5805b76f272/growth) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bd2aa5805b76f272\growth`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [HiddenRisk.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/HiddenRisk.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\HiddenRisk.zip`) |
| 挂载主事件档案 | [[[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS]] |

## 2. 实际攻击手法与静态逆向实证

- **国家级 APT 合法企业证书 + 真 PDF 双线并行实证**：外皮为加密市场研报标题、内部签名 ID 却是毫不相干的 `Education.LessonOne` 与印度金融合规公司 `Avantis Regtech` 证书，跨维度元数据背离特征极强。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_signed_fake_pdf_research_app, macos_google_drive_decoy_distraction`
  - 诱导/胁迫机制：`fake_bitcoin_price_surge_research_report_app_lure`
  - 规避与对抗特征：`valid_apple_developer_id_avantis_regtech, real_google_drive_pdf_decoy_plus_matuaner_c2, benign_codesign_id_education_lessonone`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 的 bin_certs 与 bin_beh 均为空数组，本地未提取到任何签名证书链或明文行为字符串，报告中 Avantis Regtech 证书、Education.LessonOne 标识及 matuaner 回连等 SG 层证据均无法在实测字节中复核，故剔除 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = bd2aa5805b76f272b43a595b3d73e29d0fc4647e15e87950b8f904ea26dcf053` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bd2aa5805b76f272/growth)

**实证复核摘要**：本地实体为 5,337,372 字节的 Mach-O 64-bit x86_64 可执行文件，哈希与报告一致，平台归属 macOS 可确认。但本次取证仅完成文件级魔数与哈希校验，bin_certs 与 bin_beh 均为空，样本呈不透明二进制形态，无明文签名证书或行为字符串可供静态核对。因此报告中关于 Avaltis Regtech 有效开发者证书、Google Drive 真实 PDF 掩护、matuaner 域名回连与 zshenv 持久化的论述应视为未经验证的外部情报，须降级表述并移出 SG 静态层结论。

**本地磁盘实测证据锚点**：
- 本地样本 `growth` 体积 5,337,372 字节，SHA-256 `bd2aa5805b76f272b43a595b3d73e29d0fc4647e15e87950b8f904ea26dcf053`，与报告主载荷哈希完全一致。
- 文件头魔数 `cffaedfe07000001` 证实为 Mach-O 64-bit 小端，cputype `0x01000007` 即 x86_64，与报告的平台与架构判定相符。
- ground_truth 的 `bin_certs` 与 `bin_beh` 字段均为空数组，说明本次静态取证未取得代码签名证书与行为关键词。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 中 bin_certs 为空，报告声称的 `Developer ID Application: Avantis Regtech Private Limited (2S8XHJ7948)` 与 `Education.LessonOne` 签名标识在本地字节层无任何佐证。
- ground_truth 中 bin_beh 为空，报告所述 Google Drive 真实 PDF 掩护、`matuaner[.]com/kgtjixwidu` C2 回连、zshenv 持久化均无本地实测证据支撑，属不可验证的二手情报转述。
- 报告 solvable_layers 含 SG，但样本无明文证书与行为字符串，SG 静态层在当前取证深度下不可命中，层划分与实测不符。
- 报告 `local_sample_path` 指向 unpacked 目录，而实测文件名仅为 `growth`（无扩展名），.app 外层结构未在 ground_truth 中体现。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框（仿 macOS 解锁/授权弹窗）；载体为伪装成加密研报阅读器的侧载 .app（可叠黑5 包名冒充与黑2B 全盘访问）
- **界面诱骗规格（UI 复现要素）**：窗口载体：伪装成加密货币/比特币研报阅读器的 .app（MD 所述 Avantis Regtech 签名待复核）。[实测字节] 导入 CFUserNotificationDisplayAlert，可弹原生系统风格对话框；[静态边界] 无明文标题/文案/按钮；[同族参考] 以『研报已加密，请输入密码查看』为由索取密码，并用 Google Drive 打开真实 PDF 降低戒心；应用图标伪装为 PDF/研报文档

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 定向投递伪装成加密货币研报的 .app，配合 Google Drive 上的真实 PDF 链接作掩护，诱使目标打开
- Step 2 (身份伪装/绕过): MD 称以 Avantis Regtech 的有效开发者签名获取信任；但 deep_gt 对本 Mach-O 显示 signed=false、无证书，疑为剥离的内层二进制，需复核外层 .app 与公证状态
- Step 3 (诱骗界面与交互): 通过 CFUserNotificationDisplayAlert 弹原生风格对话框索取密码（逐字文案静态不可见；[同族参考] 以解密研报为名），同时打开真 PDF 制造正常阅读假象
- Step 4 (关键系统API/命令调用): curl_easy_* 外联下载/上传，posix_spawn/popen 执行命令，dlopen 加载模块，sysctl/sysctlbyname 采集环境指纹
- Step 5 (窃密/持久化/外传): 拉取二阶段载荷并回传凭据；[同族参考] BlueNoroff 行动层面使用 zshenv/LaunchAgent 持久化，本样本静态未见持久化代码

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 导入符号 _CFUserNotificationDisplayAlert（CoreFoundation 原生对话框）
- 导入符号 _curl_easy_init/_curl_easy_setopt/_curl_easy_perform（HTTP 下载与外传）
- 导入符号 _posix_spawn/_popen/_dlopen 与 _sysctlbyname（命令执行、动态加载、环境指纹）
- code_sig.signed=false、certs/entitlements 为空，sym_count=149 且无明文 URL/高价值字符串（与 MD 所称有效签名冲突，待复核）

> **静态 vs 动态边界诚实声明**：原生弹窗能力、HTTP 外联与命令执行由导入符号表直接证实；弹窗逐字文案、假密码语义与『Avantis Regtech 有效签名』未能在本 deep_gt 复现（字符串为空、signed=false），依据 HiddenRisk 档案（archive_name_match，PWD_DIALOG）与公开报告标注同族参考，签名矛盾建议回查外层 .app。
<!-- HARMONYOS_REPRO_END -->
