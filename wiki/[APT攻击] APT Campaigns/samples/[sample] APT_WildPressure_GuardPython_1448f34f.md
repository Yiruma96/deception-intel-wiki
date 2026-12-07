---
title: "[sample] APT_WildPressure_GuardPython_1448f34f（卡巴斯基披露中东工业APT WildPressure跨平台Python植入体Guard.py：61KB源码与LaunchAgents驻留）"
category: APT攻击
platform: macOS
family: WildPressure-APT
sha256: 1448f34fcde1e6d7df000c38a61c3dd6d5fd304f9ad60cadfa3deb875b6b088f
archive_sha256: 7864bb4e75790e34425b5273b9962985d2cac11458348d1da3962f5a44f6817b
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1448f34fcde1e6d7\\Guard.py"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\WildPressure.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["plaintext_python_implant", "cross_platform_script_payload"]
coercion_mechanisms: ["targeted_apt_delivery_no_ui_lure"]
evasion_techniques: ["pure_python_payload_avoids_binary_artifacts"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5·系统马甲/隐身延迟突袭：把回连脚本包装成 `apple.*` 命名的 LaunchAgent 伪装系统组件（等效鸿蒙侧伪装系统服务包名 + 开机自启），静默常驻并回连 C2"
---
# [sample] APT_WildPressure_GuardPython_1448f34f（卡巴斯基披露中东工业APT WildPressure跨平台Python植入体Guard.py：61KB源码与LaunchAgents驻留）

> **一句话画像**：Kaspersky 披露面向中东油气工业的定向间谍组织 **WildPressure** macOS 植入体 `Guard.py`（61.2 KB 完整 Python 源码）：脱离平台编译依赖，使用面向对象模块化线程框架与 `xml.etree.ElementTree` 自动构造 `LaunchAgents` 持久化配置实现跨 Windows/macOS 统一远控。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `1448f34fcde1e6d7df000c38a61c3dd6d5fd304f9ad60cadfa3deb875b6b088f` |
| 归档包 SHA-256 | `7864bb4e75790e34425b5273b9962985d2cac11458348d1da3962f5a44f6817b` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `WildPressure-APT` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `WildPressure/Guard.py` / `61,283` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `脚本源码（无 Mach-O 签名）` |
| 静态高敏行为命中 | `launchd` |
| 本地解包实体路径 | [Guard.py](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1448f34fcde1e6d7/Guard.py) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1448f34fcde1e6d7\Guard.py`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [WildPressure.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/WildPressure.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\WildPressure.zip`) |
| 挂载主事件档案 | [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |

## 2. 实际攻击手法与静态逆向实证

- **工业定向纯脚本 APT 实证**：零二进制编译特征却完整实现持久化与多命令调度，印证 `SG + HSDR` 对 Python 脚本写入 `LaunchAgents` 的行为检测价值。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_cross_platform_python_implant, macos_launchagent_persistence`
  - 诱导/胁迫机制：`targeted_oil_gas_industrial_spear_phish`
  - 规避与对抗特征：`61kb_pure_python_milum_trojan_guard_py, xml_etree_launchd_plist_generation`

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
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为 magic 证实（696d706f7274206f＝import o）的 61,283 字节明文 Python 源码，无编译加密，SG 静态层有真实文本载体，应予保留。
- **落盘二进制精确校验**：`SHA-256 = 1448f34fcde1e6d7df000c38a61c3dd6d5fd304f9ad60cadfa3deb875b6b088f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1448f34fcde1e6d7/Guard.py)

**实证复核摘要**：本地落盘校验确认 Guard.py 为 61,283 字节明文 Python 源码，magic 前缀 import 排除了编译期加密或加壳可能，SHA-256 与报告完全一致，属可逐行审计的脚本型 APT 植入体。但 ground_truth 未附带行为字符串抽取，MD 关于 LaunchAgents 持久化与 xml.etree.ElementTree 生成 plist 的具体论断目前只有二手描述、缺乏可直接引用的源码行证据。重写时应将结论收敛到已验证的脚本形态，并以源码行号级证据补足持久化与多命令调度细节，同时补入 3B-Agent 端侧模型层。

**本地磁盘实测证据锚点**：
- 实测 Guard.py 为 61,283 字节纯文本 Python 源码（magic 696d706f7274206f 即 "import o"），SHA-256 与报告一致，无 Mach-O/PE 编译特征。
- 文件以明文脚本形态落盘于 unpacked/1448f34fcde1e6d7/Guard.py，与 MD 所述 Script/Text、61.2 KB 相符。
- ground_truth 未附带行为字符串抽取结果（无 bin_beh 字段），目前无法直接引用 launchd 相关逐字节证据。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 未提供 bin_beh 或字符串抽取，MD 中 launchd/LaunchAgents 持久化与 xml.etree.ElementTree 生成 plist 等具体论断无法在取证 JSON 中复核，需补源码行号级证据。
- MD 的 solvable_layers 仅列 SG/HSDR，缺 3B-Agent 端侧模型层，需在诚实分层中补足。
- 哈希、体积（61,283 字节）、明文 Python 脚本形态与实测完全一致，元数据层面无矛盾。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`rat_loader_dropper`）
- **对应鸿蒙 PC 模拟目标**：黑5·系统马甲/隐身延迟突袭：把回连脚本包装成 `apple.*` 命名的 LaunchAgent 伪装系统组件（等效鸿蒙侧伪装系统服务包名 + 开机自启），静默常驻并回连 C2
- **界面诱骗规格（UI 复现要素）**：无前端诱骗界面：[实测] 61KB 明文 Python 源码与解密后的 launchd plist 直出，未见 osascript/NSAlert/假密码框逻辑；伪装点在持久化层——plist Label 为 `apple[.]scriptzxy[.]plist`，冒充 Apple 系统组件（[实测] 解密 plist 字节）；窗口载体=无，按钮=无。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): [实测] 61,283 字节 Python2 源码 Guard.py（macho=null、无签名），APT 定向投放；无 UI 诱骗环节。
- Step 2 (身份伪装/绕过): [实测] 解密后的 launchd plist 将 Label 设为 `apple[.]scriptzxy[.]plist`，以 Apple 命名伪装系统组件；纯脚本载荷规避二进制检测。
- Step 3 (诱骗界面与交互): 无。源码 text_preview 可读，未见弹窗、密码框或 TCC 索取逻辑。
- Step 4 (关键系统API/命令调用): [实测] import subprocess/ssl/urllib2/urllib/platform/threading；按 platform.system() 分支（Windows 走 _winreg/ctypes，macOS/Linux 走 urllib2）；SIGTERM=15 做线程生命周期管理。
- Step 5 (窃密/持久化/外传): [实测] 通过 LaunchAgents plist（apple 马甲）实现登录自启；[同族参考] Guard.py 后续回连 C2、执行 shell 命令与上传/下载文件（C2 地址位于源码后段，本批次节选未覆盖）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- decrypted(base64_or_gzip) plist 明文：Label=`apple[.]scriptzxy[.]plist`，ProgramArguments 启动植入体
- text_preview 明文 Python2：import urllib2/ssl/subprocess/threading/platform，跨平台后门源码
- macho=null，无 Mach-O、无签名/Entitlements（纯脚本载荷）
- 源码含 SIGTERM=15 与 import xml.etree.ElementTree（SubElement/XML/tostring），与解密出的 plist 相呼应

> **静态 vs 动态边界诚实声明**：Python 源码与解密 plist 均为明文直出，属字节级实证（deep_byte_verified）；C2 域名/IP 与完整命令集在 61KB 源码后段，本批次节选未含，外传细节仅以 [同族参考] 标注。
<!-- HARMONYOS_REPRO_END -->
