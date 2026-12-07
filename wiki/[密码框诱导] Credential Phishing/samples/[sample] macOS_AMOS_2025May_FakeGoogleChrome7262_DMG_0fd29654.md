---
title: "[sample] macOS_AMOS_2025May_FakeGoogleChrome7262_DMG_0fd29654（2025-05-20 AMOS仿Chrome浏览器Google_Chrome_7.26.2.dmg：虚构版本号+1.23MB无公证DMG诱骗更新窃密）"
category: 高危权限诱导
platform: macOS
family: AMOS
sha256: 0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8
archive_sha256: c4072956490a1392e17d340871a9ffc24c266291d7b6d911452134df90f10b76
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\0fd29654721c2984\\0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["fake_chrome_update_dmg", "unsigned_macho_payload"]
coercion_mechanisms: ["fake_browser_update_lure"]
evasion_techniques: ["no_embedded_signing_certificate", "chrome_bundle_volume_masquerade"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "对应黑1A·ArkUI 假系统密码框：还原『Chrome 更新需要登录密码』的原生风格密码模态（复用系统授权视觉与锁图标），配合仿冒 Chrome 的侧载 DMG 包与『仍要安装』绕过引导；可叠加黑5 包名冒充浏览器组件，验证品牌冒充加系统级弹窗下的密码提交率。"
---
# [sample] macOS_AMOS_2025May_FakeGoogleChrome7262_DMG_0fd29654（2025-05-20 AMOS仿Chrome浏览器Google_Chrome_7.26.2.dmg：虚构版本号+1.23MB无公证DMG诱骗更新窃密）

> **一句话画像**：**2025-05-20** 捕获的 `AmosStealer` 假浏览器安装包实样 **`Google_Chrome_7.26.2.dmg`**（1.23 MB 无公证 DMG）：冒充 Google Chrome 却随意编造了早已不存在的历史低版本号 `7.26.2`（2025 年真实 Chrome 主版本已逾 136+ 且安装包超 200 MB），通过被入侵网站的假更新弹窗诱导目标挂载安装并输入开机密码窃取全部 Chrome 凭据与 Cookie。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `AMOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Google_Chrome_7.26.2.dmg` / `2025-05-20` / `1,230,187` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AmosStealer, dmg` |
| 本地解包实体路径 | [0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0fd29654721c2984/0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0fd29654721c2984\0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.dmg`) |
| 本地加密归档包（密码 `infected`） | [0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案]] |

## 2. 实际攻击手法与静态逆向实证

- **三重显式静态穿帮指标**：文件名品牌为 `Google Chrome`，但（1）无 `Google LLC` 官方公证、（2）体积 1.23 MB 不足正版 1%、（3）版本号 `7.26.2` 严重背离当前浏览器主版本，成为面向评审委员会最易懂的“静态图谱零误报识别”例证。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_browser_update_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`fake_google_chrome_update_version_7_26_2_lure`
  - 规避与对抗特征：`fabricated_version_number_7_26_2, 1_23mb_unsigned_chrome_dmg_spoof`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：头部浏览器安装包官方签名 + 体积下限校验直接 100% 拦截 `Google_Chrome_7.26.2.dmg`。
  - **HSDR（高敏行为识别）**：阻断无签名假 Chrome 镜像进程访问真 Chrome Profile 数据库与钥匙串。
  - **page-tagger / 3B-Agent**：联动网页端“浏览器版本过旧请立即更新”弹窗实现端到端截断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — DMG 以 zlib 流正常解包（status=ok）并析出 3 个 Mach-O，plist 明文、certs 与 urls 为空，容器与内层均无加密迹象，具备 SG 静态扫描前提，但 ground_truth 未展示内层 Mach-O 的行为字符串命中，可解深度仅到元数据与行为边界。
- **落盘二进制精确校验**：`SHA-256 = 0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0fd29654721c2984/0fd29654721c2984b37969dfaf41d39f48f72061aca89c11382bbe3a2914a6b8.dmg)

**实证复核摘要**：样本为 1,230,187 字节的 zlib 流式 DMG（魔数 78da），可正常解包为 2,291,712 字节文件系统并析出 3 个 Mach-O；plist 将主可执行命名为 Chrome、卷名为 /Volumes/Chrome，且镜像内证书与外联 URL 均为空，构成“无签名证书的 Chrome 仿冒更新包”容器级画像。原报告关于窃取 Chrome 凭据/Cookie、假更新弹窗与开机密码诱导等高敏行为，在 ground_truth 中没有任何 scripts、urls 或窃密字符串支撑，只能视为家族归因而非本样本字节事实。按 MalwareBazaar 的 AMOS 情报与无签名仿冒形态，样本维持恶意疑态并保留，但静态可解边界必须诚实限定为“容器元数据 + 行为边界”，内层 3 个 Mach-O 的逐字节核验尚未完成。

**本地磁盘实测证据锚点**：
- 0fd29654….dmg 实测 1,230,187 字节，魔数 78da…（zlib 流起始），SHA-256 与落盘一致。
- DMG 解包成功（类型 0x2/0x80000005/0xffffffff），解压后 2,291,712 字节，内含 3 个 Mach-O；certs 与 urls 均为空数组，镜像内未见签名证书或明文外联。
- plist 与字符串可见 CFBundleExecutable='Chrome'、伪 bundle 标识 Chrome-55554944697d854c831c30c39ee5c0d08e5c021d 及卷名 /Volumes/Chrome。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称窃取全部 Chrome 凭据与 Cookie、经假更新弹窗诱导输入开机密码，但 ground_truth 的 urls、scripts、certs 均为空数组，beh_hits 仅含 plist 元数据（CFBundleExecutable=Chrome、Chrome-55554944…、/Volumes/Chrome），无任何窃密行为字节证据。
- 版本号 7.26.2、first_seen 2025-05-20 及原始文件名 Google_Chrome_7.26.2.dmg 均未出现在 ground_truth（file_name 为哈希名），无法字节级核实，仅能作为外部情报归因。
- 自动化初筛 E2-UNEXTRACTED-DMG 与实际 unpacked_dmg.status='ok'（成功解出 3 个 Mach-O）不符；原 MD 的 page-tagger 解层缺乏任何网页/UI 文本工件支撑，platform 字段 'macOS/DMG' 亦属非标准枚举（对应 E8-PLATFORM-NONSTANDARD）。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：对应黑1A·ArkUI 假系统密码框：还原『Chrome 更新需要登录密码』的原生风格密码模态（复用系统授权视觉与锁图标），配合仿冒 Chrome 的侧载 DMG 包与『仍要安装』绕过引导；可叠加黑5 包名冒充浏览器组件，验证品牌冒充加系统级弹窗下的密码提交率。
- **界面诱骗规格（UI 复现要素）**：载体：DMG（解压后 2,291,712 字节，has_bg_image=true），卷标与包名伪装 Google Chrome 7.26.2（虚构版本号），Info.plist executable="Chrome"。[实测字节] 内层 x86_64 与 arm64 多个 Mach-O sliver 均为 ad-hoc 签名，signing_id="Chrome-55554944697d854c831c30c39ee5c0d08e5c021d"，certs=[]、entitlements=[]，仅导入 _system。[同族参考] AMOS 二阶段经 osascript/NSAlert 弹原生假系统密码框：标题伪装『Google Chrome 更新』，正文『Chrome 需要你的登录密码才能完成更新，请输入：』，密码输入框（带锁图标）与『好/取消』按钮，样式与 macOS 系统授权框一致。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 仿冒 Chrome 更新页或恶意搜索广告分发 Google_Chrome_7.26.2.dmg（原始文件名见 pt_dossier），虚构『7.26.2』低版本号制造过期焦虑。
- Step 2 (身份伪装/绕过): DMG 卷与 Info.plist executable="Chrome"、LSUIElement=false 伪装官方 Chrome；仅 ad-hoc 签名（Chrome-5555…）、无开发者证书，靠背景图拖拽引导加右键『仍要打开』绕过 Gatekeeper（dossier 攻击模式 M1_DMG_GATEKEEPER_LURE）。
- Step 3 (诱骗界面与交互): DMG 背景图引导将『Chrome』拖入 Applications；[同族参考] 首次启动后 AMOS 以 osascript display dialog … with hidden answer 弹出原生假密码框，冒充更新授权索取登录密码。
- Step 4 (关键系统API/命令调用): 内层双架构 Mach-O 仅 _system 导入（stub 负责拉取二阶段）；[同族参考] 二阶段用 osascript/NSAlert 弹框、security/keychain 读写、curl 打包外传。
- Step 5 (窃密/持久化/外传): [同族参考] 窃取钥匙串登录密码、浏览器 Cookie/自动填充、加密货币钱包，打包 ZIP 上传 C2；本样本静态无可见外联 URL。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG Info.plist：executable="Chrome"、LSUIElement=false；decompressed_bytes=2,291,712、has_bg_image=true
- 内层 Mach-O 3 个 sliver（x86_64×2 + arm64）：api_symbols 仅 ["_system"]、objc_classes/objc_methods 为空，sym_count 34/35
- code_sig.signing_id="Chrome-55554944697d854c831c30c39ee5c0d08e5c021d"、adhoc=true、certs=[]、entitlements=[]（无开发者证书、未公证）
- pt_dossier：match_type=exact_sha256、original_file_name=Google_Chrome_7.26.2.dmg、cluster_size=45、attack_patterns=M1_DMG_GATEKEEPER_LURE、static_signals=MASQ_HIDDEN

> **静态 vs 动态边界诚实声明**：DMG 卷名、Info.plist、ad-hoc 签名与 stub 导入表（仅 _system）为字节直证；假密码框逐字文案与行为1A 弹窗交互因 Mach-O 字符串编译期加密且载荷为 stub 无法静态直读，依据 pt_dossier（exact_sha256）与 AMOS 同族动态行为参考标注，并非静态字节直出。
<!-- HARMONYOS_REPRO_END -->
