---
title: "[sample] macOS_MB_FakeWSJ_WallStreetJournal_DMG_ab631968（仿华尔街日报WSJ macOS磁盘映像实样：179KB Ad-Hoc签名DMG借财经新闻品牌诱骗金融高管挂载窃密）"
category: 密码框诱导
platform: macOS
family: FakeWSJ-Stealer-DMG
sha256: ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae
archive_sha256: 58f1699e092f768b12aff277c2aaad219babedfb9802d5675a2f8981eb1e29fc
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ab6319681e94ab31\\ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_fake_brand_dmg", "unsigned_app_bundle"]
coercion_mechanisms: ["wall_street_journal_brand_impersonation"]
evasion_techniques: ["fake_brand_dmg_container", "no_scripts_urls_or_certs", "payload_hidden_in_embedded_machos"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "鸿蒙 PC 侧载安装绕过（黑 Gatekeeper·DMG 侧载）：仿华尔街日报 WSJ 品牌安装包 + 包名 com.utils.WSJ 冒充正常应用，引导用户关闭应用市场安全校验后侧载安装；安装后以 _system 等价 shell/命令执行拉起后续窃密或弹窗"
---
# [sample] macOS_MB_FakeWSJ_WallStreetJournal_DMG_ab631968（仿华尔街日报WSJ macOS磁盘映像实样：179KB Ad-Hoc签名DMG借财经新闻品牌诱骗金融高管挂载窃密）

> **一句话画像**：本地 MalwareBazaar macOS 样本库捕获的财经媒体仿冒实样 **`WSJ`**（179.2 KB DMG，内部 Ad-Hoc 签名标识 **`WSJ-9bd99684c76ca7998cde26789248b95af0439591`**）：冒充知名财经媒体《华尔街日报》（Wall Street Journal）桌面客户端或付费研报阅读器，专门面向金融、投资与高管人群投放，诱导挂载并绕过拦截运行后窃取系统口令与浏览器金融会话。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `FakeWSJ-Stealer-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.dmg` / `DMG` / `179,197` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `WSJ-9bd99684c76ca7998cde26789248b95af0439591` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ab6319681e94ab31/ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ab6319681e94ab31\ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.dmg`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案]] |

## 2. 实际攻击手法与静态逆向实证

- **“品牌短名 + 随机哈希”Ad-Hoc DMG 生成器特征**：与同库捕获的 `installer-71fa92e3...`（`013c6bba`）和 `Launcher-19a9b3b7...`（`12f1e8ea`）采用完全一致的 `<LureName>-<40位哈希>` Ad-Hoc 签名命名范式，印证黑产通过自动化构建流水线批量换皮财经/办公品牌 DMG。
- **179 KB 极小体积异常**：真实媒体客户端远大于 179 KB，极易被 `SG` 体积与公证双维度识别。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_brand_dmg_installer, macos_credential_stealer`
  - 诱导/胁迫机制：`wall_street_journal_wsj_financial_media_lure`
  - 规避与对抗特征：`179kb_adhoc_signed_wsj_hex_id_dmg, lightweight_stager_inside_dmg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：精准拦截无 Dow Jones/WSJ 官方公证、体积 < 500 KB 且带 `<Brand>-<40hex>` Ad-Hoc 临时签名的伪造财经客户端 DMG。
  - **HSDR（高敏行为识别）**：阻断挂载执行后发起的密码窗弹窗与钥匙串/Cookie 窃取。
  - **3B-Agent**：对要求下载 `.dmg` 查看新闻或财经研报的异常导流页发出高危提示。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — DMG 虽成功解包，但只得到 bundle 元数据；内部 3 个 Mach-O 没有任何行为明文、URL、脚本或证书，SG 静态层没有可验证的恶意内容信号，故剔除 SG 静态层结论。
- **落盘二进制精确校验**：`SHA-256 = ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ab6319681e94ab31/ab6319681e94ab31624c7ffbe9f8d5b4abea88b737e5fd97e290a69b992665ae.dmg)

**实证复核摘要**：本地 DMG 已成功解包，确认它是 179,197 字节的容器，内含 bundle 标识 com.utils.WSJ、名称 WSJ 的应用与 3 个 Mach-O；但解包结果中脚本、URL、证书均为空，仅有 plist 样板串。仿冒华尔街日报的品牌元数据可以验证，但原报告所补全的 ad-hoc 签名标识、系统口令与浏览器金融会话窃取能力，在 ground_truth 中没有任何行为证据。内部 Mach-O 内容不可静态展开，故无法确认假密码弹窗是否存在，只能按品牌仿冒容器归于静默窃密子赛道并声明静态边界。

**本地磁盘实测证据锚点**：
- 实样 ab631968...dmg 在本地存在，大小为 179,197 字节，解包状态为 ok，解压后 1,398,784 字节。
- 解包 plist 显示 CFBundleIdentifier com.utils.WSJ、CFBundleName WSJ、CFBundleExecutable WSJ、LSMinimumSystemVersion 10.15，内含 3 个 Mach-O。
- scripts、urls、certs 均为空，beh_hits 仅有一条 Apple plist DTD 样板串，未见假密码框、网页登录框或银行覆盖层字节证据。

**自查纠偏记录（较旧版报告修正项）**：
- 自动化初筛标记 E2-UNEXTRACTED-DMG 与 ground_truth 不符：解包状态为 ok，解压后 1,398,784 字节，已取得 plist 与 3 个 Mach-O。
- 原 MD 声称样本具有 Ad-Hoc 签名标识 WSJ-9bd99684c76ca7998cde26789248b95af0439591，但 ground_truth 的 certs 为空，签名标识无法核实。
- 原 MD 称其窃取系统口令与浏览器金融会话、面向金融高管投放，但解包结果 scripts、urls 为空且没有任何行为字符串，相关能力与投放方式均属未经证实的推断。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：鸿蒙 PC 侧载安装绕过（黑 Gatekeeper·DMG 侧载）：仿华尔街日报 WSJ 品牌安装包 + 包名 com.utils.WSJ 冒充正常应用，引导用户关闭应用市场安全校验后侧载安装；安装后以 _system 等价 shell/命令执行拉起后续窃密或弹窗
- **界面诱骗规格（UI 复现要素）**：[实测字节] DMG 解包成功（1,398,784 字节）：卷内 App bundle_name=WSJ、bundle_id=com.utils.WSJ、executable=WSJ、LSUIElement=false、usage_descs 为空；has_bg_image=false、scripts=[]、dmg_strings=[]，即标准“拖入 Applications”磁盘映像窗口 + WSJ 品牌应用图标（档案 original_file_name=WSJ.dmg）。[同族参考] 打开 App 后以财经新闻界面掩护并索取凭据；应用内文案无静态字节可证（档案 verbatim_dialogs 为空），复刻时应先动态抓取原文再定稿。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 179,197 字节 WSJ.dmg，经外部渠道下载后双击挂载；来源 URL 静态不可见（dmg_strings=[]）。
- Step 2 (身份伪装/绕过): 卷内 App 以 com.utils.WSJ 标识、ad-hoc 签名（signing_id=com.utils.WSJ、certs=[]）无公证；首次启动被 Gatekeeper 拦截后，诱导用户“右键→打开/仍要打开”完成绕过，即档案攻击模式 M1_DMG_GATEKEEPER_LURE。
- Step 3 (诱骗界面与交互): 默认 DMG 窗口展示 WSJ.app，引导拖拽安装并双击打开；无背景图、无脚本、无许可协议，靠品牌名与图标降低戒心。
- Step 4 (关键系统API/命令调用): 内层 3 个 Mach-O（x86_64×2、arm64×1）均仅导入 _system，经 system() 拉起 shell，同族用于 osascript 假弹窗、security 取钥匙串等（具体命令行静态不可见）。
- Step 5 (窃密/持久化/外传): 无明文 URL/域名；[同族参考] 安装后窃取浏览器凭据/钥匙串并回传，持久化与 C2 细节静态不可见。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- DMG plist：bundle_id=com.utils.WSJ、bundle_name=WSJ、executable=WSJ、LSUIElement=false、usage_descs 空
- dmg.has_bg_image=false、scripts=[]、dmg_strings=[]；解压 1,398,784 字节
- 内层 3 个 Mach-O 全为 adhoc 签名，signing_id=com.utils.WSJ、certs=[]，frameworks=Foundation/libobjc.A
- 内层 Mach-O 唯一导入 API 为 _system（shell 命令执行通道）

> **静态 vs 动态边界诚实声明**：DMG 结构、bundle 标识、内层 Mach-O 与 _system 通道均为字节实证；应用内弹窗、C2 与窃密内容无明文可证，按同名档案（exact_sha256，MB-c017，攻击模式 M1_DMG_GATEKEEPER_LURE）标注同族参考。档案 static_signals=MASQ_HIDDEN 与实测 LSUIElement=false 不符，隐身/系统马甲行为仅作弱参考。
<!-- HARMONYOS_REPRO_END -->
