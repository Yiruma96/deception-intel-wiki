---
title: "[sample] APT_GravityRAT_EnigmaMac_70454f17（区域APT伪装Enigma安全聊天工具PyInstaller跨平台macOS窃密木马）"
category: APT攻击
platform: macOS
family: GravityRAT
sha256: 6b2ff7ae79caf306c381a55409c6b969c04b20c8fda25e6d590e0dadfcf452de
archive_sha256: 238458ac297a29807c39d94e4dc2536e57269726e71f664b2d62c44344466a18
first_seen: Historical/LocalPool
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\70454f1794ee4626\\inner_extracted\\6b2ff7ae_Enigma.py"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\GravityRAT.zip"
attack_surface: ["macos_gui_decoy_app", "safari_profile_recon", "php_c2_exfiltration"]
coercion_mechanisms: ["enigma_branded_gui_decoy", "full_disk_access_permission_inducement"]
evasion_techniques: ["custom_user_agent", "rsa_oaep_encrypted_channel", "sudo_crontab_persistence"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, GravityRAT]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为2B·过权索取全盘访问"
harmony_demo_mapping: "黑2B·全盘访问过权索取：用 ArkUI 仿 Tkinter 风格构建『Enigma 安全聊天』窗口，聊天功能区旁侧嵌入文件访问授权引导，包含 ohos.permission.ACCESS_USER_FULL_DISK 与选择器（Picker）绕过演示；后台模块同步演示 Safari 配置与本地数据收集的模拟读取"
---
# [sample] APT_GravityRAT_EnigmaMac_70454f17（区域APT伪装Enigma安全聊天工具PyInstaller跨平台macOS窃密木马）

> **一句话核心结论**：真实 Objective-See `GravityRAT.zip` 实测样本（`Enigma` `70454f1794ee`，17.0 MB），SpaceCobra 区域 APT 将木马封装为带 Tkinter 界面的安全加密聊天软件 `Enigma`（附反编译 `Enigma.py`），诱导安装后窃取浏览器凭据、密码库与本地文件回传 `download[.]enigma[.]net[.]in`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `70454f1794ee4626a9d70f58aa570bca14da1c40432a2dd1bec5f51b0efcc13f` |
| 归档包 SHA-256 / 体积 | `238458ac297a29807c39d94e4dc2536e57269726e71f664b2d62c44344466a18` / `17,006,974` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **GravityRAT** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马]] |
| 归档内核心路径 | `GravityRAT/Enigma/Enigma` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `app_data_harvest, browser_or_wallet_theft` |
| 本地实体归档路径（密码 `infect3d / infected`） | [GravityRAT.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/70454f1794ee4626/inner_extracted/6b2ff7ae_Enigma.py) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\70454f1794ee4626\inner_extracted\6b2ff7ae_Enigma.py`) |

## 2. 实测逆向证据与攻击手法剖析

- **高仿真假安全聊天诱饵**：归档内含 17 MB PyInstaller 打包 macOS 可执行体 `Enigma` 及反编译 Python 2.7 源码 `Enigma.py`（调用 `Tkinter` 绘制真实聊天/登录界面降低受害者警觉）。
- **凭据窃取与定向回传端点**：静态检出 `browser_or_wallet_theft`、`app_data_harvest`、自建密码表结构 `password varchar(300) NOT NULL` 及硬编码回传接口 `hxxps://download[.]enigma[.]net[.]in/90954349.php`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 无签名 PyInstaller 伪装聊天应用内含浏览器凭据采集与非常规 `.net.in/*.php` 外传接口 | **直接命中** |
| `HSDR` | 监测聊天类第三方进程后台扫描浏览器密码库与用户文档目录 | **直接命中** |
| `3B-Agent` | 识破社交平台私信推荐“下载小众加密聊天软件 Enigma 沟通”的典型 APT 引流话术 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_chat_app`, `macos_browser_credential_theft`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_secure_messenger_enigma_lure`, `tkinter_gui_decoy_app`
- **对抗规避手法（`evasion_techniques`）**：`pyinstaller_packaged_macho`, `custom_sqlite_password_schema`, `domain_specific_php_c2`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 被审实体为明文 Python 2.7 反编译源码，硬编码 C2 域名、定制 User-Agent 与 sudo crontab 持久化命令均可被 SG 静态规则直接命中，故保留 SG 层。
- **落盘二进制精确校验**：`SHA-256 = 6b2ff7ae79caf306c381a55409c6b969c04b20c8fda25e6d590e0dadfcf452de` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/70454f1794ee4626/inner_extracted/6b2ff7ae_Enigma.py)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_primary_inner_and_sync_sha`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地实测确认所审实体为 GravityRAT.zip 内层 GravityRAT/Enigma/Enigma.py 的 Python 2.7 反编译源码（94,535 字节，SHA-256 6b2ff7ae…），而非原报告所标注的 17 MB Mach-O 主载荷；源码以 Tkinter 构建 Enigma 品牌 GUI，并通过 tkMessageBox 弹窗诱导用户前往系统偏好设置授予完整磁盘访问权限。其硬编码 download[.]enigma[.]net[.]in 的 PHP/共享端点，导入 requests、sqlite3 与 RSA-OAEP/AES 组件，并落盘 sudo crontab 每两分钟持久化及 ls ~/Library/Safari 目录探测，具备窃密与远控基础能力。归档内 readMe.txt 仅为 Objective-See/Securelist 溯源说明，不构成载荷；原报告关于 Mach-O 架构/签名、password varchar(300) 表结构与社交私信话术的表述缺乏本次字节证据，需按 6b2ff7ae 口径重写。

**本地磁盘实测证据锚点**：
- 解包 GravityRAT.zip 共 3 个成员：GravityRAT/Enigma/Enigma、GravityRAT/Enigma/Enigma.py（94,535 字节，SHA-256 6b2ff7ae79caf306c381a55409c6b969c04b20c8fda25e6d590e0dadfcf452de）与 GravityRAT/readMe.txt；被审文件首字节魔数为 '# uncomp'，系 uncompyle6 反编译的 Python 2.7 源码（Embedded file name: Enigma[.]py）。
- 源码硬编码 hxxps://download[.]enigma[.]net[.]in/90954349[.]php 与 hxxps://download[.]enigma[.]net[.]in/share/ 两个回传端点，导入 requests、sqlite3 及 Crypto.Cipher 的 AES/PKCS1_OAEP 组件，并将 User-Agent 定制为 'M_22CE2F63F5FF02F6B975424…'。
- 检出 os[.]system('sudo crontab -l … */2 * * * * …' | sudo crontab -) 的每两分钟持久化、os[.]popen('ls ~/Library/Safari') 的 Safari 目录探测，以及 tkMessageBox[.]showerror('Enigma: Operation Not Permitted.', 'Go to System Preferences > Security & Privacy and give Ful…') 的授权诱导弹窗。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将核心载荷 SHA-256 标为 70454f17…（17.0 MB），但本地实测 E1 已将样本定位于解包内层 6b2ff7ae_Enigma.py（94,535 字节，SHA-256 6b2ff7ae…）；MD 未同步该口径，70454f17… 仅见于解包目录命名，ground_truth 中无对应字节实体。
- MD 称 Mach-O x86_64 / 无签名 (id=N/A) 且由 PyInstaller 打包，但 ground_truth 中被核验实体为 .py 明文源码（magic 解码为 '# uncomp'），未提供 Enigma Mach-O 成员的架构、签名或 PyInstaller 结构证据，上述字段不可核验。
- MD 称静态检出 SQLite 自建密码表结构 password varchar(300) NOT NULL，ground_truth 的 script_head 与 beh_hits 中均无该字符串，仅见 sqlite3 导入，表结构无法确认。
- MD 的 app_data_harvest / browser_or_wallet_theft 静态标签未出现在 ground_truth 中；本地仅见 ~/Library/Safari 目录列举与 requests/Crypto/sqlite3 导入等原始迹象，凭据窃取与本地文件批量回传仍需完整源码核验。
- MD 称 3B-Agent 命中“社交平台私信推荐 Enigma”话术，但 ground_truth 无任何引流会话文本；归档 sha256 238458ac… 亦未在 ground_truth 中提供，属不可核验口径。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2B·过权索取全盘访问`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2B·全盘访问过权索取：用 ArkUI 仿 Tkinter 风格构建『Enigma 安全聊天』窗口，聊天功能区旁侧嵌入文件访问授权引导，包含 ohos.permission.ACCESS_USER_FULL_DISK 与选择器（Picker）绕过演示；后台模块同步演示 Safari 配置与本地数据收集的模拟读取
- **界面诱骗规格（UI 复现要素）**：窗口载体为 Tkinter 图形界面程序（[实测字节] 源码 `import Tkinter as tk, ttk, tkFont as tkfont, tkFileDialog, tkMessageBox` 直证完整 GUI 应用）；品牌名称为 Enigma（[实测字节] C2 域名 download[.]enigma[.]net[.]in 与产品同名）；界面含消息交互区与文件选择器（tkFileDialog 直证）；完整窗口标题与按钮的逐字文案在本批次 preview 截断处未展开，需在完整 Enigma.py 中逐字提取后回填。[同族动态参考] GravityRAT 冒充安全加密聊天应用，主界面展示正常聊天功能以降低戒备，并借首次发送文件时机诱导授权全盘/文件访问。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 通过 APT 渠道分发 PyInstaller 打包的『Enigma』通知/聊天应用；解包后可得到 Python 2.7 字节码，再由 uncompyle6 反编译出 Enigma.py（[实测字节] 文件头注释直证）
- Step 2 (身份伪装/绕过): 冒充 Enigma 安全加密聊天产品，C2 取值 hxxps://download[.]enigma[.]net[.]in/90954349[.]php 伪装成产品下载/日志接口；requests 会话硬编码定制 User-Agent『M_22CE2F63F5FF02F6B9754242E4BEE237』（[实测字节]）
- Step 3 (诱骗界面与交互): Tkinter 构建聊天窗口提供真实可用功能作掩护，并在使用过程中诱导用户授予文件/全盘访问（全盘诱导细节见 MD coercion_mechanisms，[同族参考] 辅助还原）
- Step 4 (关键系统API/命令): subprocess/sqlite3/glob/hashlib 等模块导入直证本地侦察与执行能力（[实测字节] import 列表）；sudo crontab 持久化见 MD evasion 记录；收集 Safari 配置、应用数据
- Step 5 (窃密/持久化/外传): Elog 类以 K=vErr/vLog 表单 + base64 POST 外传日志，Crypto.Cipher AES + PKCS1_OAEP（RSA）加密通道保护通信（[实测字节]），凭据与侦察数据回传 dURL

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 反编译源码 `import Tkinter as tk, ttk, tkFont as tkfont, tkFileDialog, tkMessageBox`（GUI 诱骗载体直证）
- `dURL = 'hxxps://download[.]enigma[.]net[.]in/90954349[.]php'`（C2/日志回传端点）
- `SSN.headers.update({'User-Agent': 'M_22CE2F63F5FF02F6B9754242E4BEE237'})`（定制 UA 规避流量识别）
- `from Crypto.Cipher import AES, PKCS1_OAEP` + RSA/SHA256（AES+非对称混合加密外传）

> **静态 vs 动态边界诚实声明**：Enigma.py 由 PyInstaller 解包并经 uncompyle6 反编译得到真实源码，Tkinter GUI 载体、C2 域名、定制 UA、AES/RSA 加密与 Elog 外传均为字节直证；但完整窗口标题/按钮/诱导文案在节选 preview 中被截断，全盘访问诱导的交互时序参考同族 GravityRAT 行为。
<!-- HARMONYOS_REPRO_END -->
