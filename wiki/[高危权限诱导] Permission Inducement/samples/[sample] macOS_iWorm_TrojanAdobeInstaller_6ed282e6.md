---
title: "[sample] macOS_iWorm_TrojanAdobeInstaller_6ed282e6（OSX.iWorm木马化Adobe安装器核心载荷：UPX加壳+AuthorizationExecuteWithPrivileges提权+LaunchDaemons）"
category: 高危权限诱导
platform: macOS
family: OSX.iWorm
sha256: 6ed282e6e54ccbec80b16bb39fbdf465576215a94ff1b7875fc8b28d29392fb6
archive_sha256: ad8f82ff0012aabbd6e31f41cc828c4499130506240cc1a209d7e8356619359c
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6ed282e6e54ccbec\\0"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\iWorm.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["pirated_adobe_installer_lure", "upx_packed_macho"]
coercion_mechanisms: ["pirated_adobe_install_lure", "admin_credential_prompt"]
evasion_techniques: ["upx_packing", "unsigned_payload"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_a11y_domino_antirevoke
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "黑4：模拟管理员提权成功后以 root 级后台守护常驻（对应 LaunchDaemons 不可轻易移除的防撤权形态）；鸿蒙 PC 侧以系统服务/自启动常驻 + 提权弹窗诱骗等价复现（无 root，用普通权限等价表达）"
---
# [sample] macOS_iWorm_TrojanAdobeInstaller_6ed282e6（OSX.iWorm木马化Adobe安装器核心载荷：UPX加壳+AuthorizationExecuteWithPrivileges提权+LaunchDaemons）

> **一句话画像**：感染逾 1.7 万台 Mac 的著名僵尸网络 `OSX.iWorm` 恶意核心实样（177 KB 无签名 UPX 壳二进制，从混杂合法 `AdobePIM.dylib` 的木马化 `Install.app` 中精准分离）：借盗版 Adobe 安装向导触发 `AuthorizationExecuteWithPrivileges` 索密提权，随后写入系统级 `LaunchDaemons` 并独创以 Reddit 帖子搜索作为死信箱寻址 C2。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `6ed282e6e54ccbec80b16bb39fbdf465576215a94ff1b7875fc8b28d29392fb6` |
| 归档包 SHA-256 | `ad8f82ff0012aabbd6e31f41cc828c4499130506240cc1a209d7e8356619359c` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.iWorm` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `iWorm/Install.app/Contents/MacOS/0` / `177,044` 字节 |
| 载荷形态 / 签名链 | `Mach-O Mach-O` / `无签名` (`id=N/A`) |
| Bundle ID / 名称 / 隐身标记 | `com.adobe.AAM.AdobeUpdaterInventoryFramework` / `UpdaterInventory` / `LSUIElement=None` |
| 静态高敏行为命中 | `auth_privesc, launchd` |
| 本地解包实体路径 | [0](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6ed282e6e54ccbec/0) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6ed282e6e54ccbec\0`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [iWorm.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/iWorm.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\iWorm.zip`) |
| 挂载主事件档案 | [[[事件] OSX.iWorm捆绑盗版Photoshop与Office安装向导骗取管理员密码感染一万七千台Mac并借Reddit寻址案]] |

## 2. 实际攻击手法与静态逆向实证

- **真假混合安装包（Trojanized Installer）经典实证**：包内刻意保留真实签名 `AdobePIM.dylib` 提升可信度，恶意主体则用 UPX 加壳隐藏，要求 `SG` 对 `.app` 包内**所有可执行体与脚本**逐一验签而非仅检主签名。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_trojanized_pirated_adobe_installer, macos_admin_privesc_botnet`
  - 诱导/胁迫机制：`pirated_adobe_photoshop_install_wizard_password_prompt`
  - 规避与对抗特征：`upx_packed_macho_bundled_with_legit_adobe_dylibs, reddit_search_dead_drop_c2`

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
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — UPX 加壳后 bin_beh 仅剩 packer 标记与 plist DTD，无明文行为串，SG 静态层不可解。
- **落盘二进制精确校验**：`SHA-256 = 6ed282e6e54ccbec80b16bb39fbdf465576215a94ff1b7875fc8b28d29392fb6` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6ed282e6e54ccbec/0)

**实证复核摘要**：该样本为 177,044 字节的 32 位 Mach-O（magic cefaedfe），哈希核实无误，bin_beh 仅命中 UPX 加壳标记与 plist DTD，代码体处于压缩封装状态、无明文行为字符串。原报告所述 AuthorizationExecuteWithPrivileges 提权、LaunchDaemons 持久化、Reddit 死信箱寻址与 Adobe 安装向导索密等机制，均来自家族情报而非本地字节可验证事实。静态分析边界应诚实界定为不透明加壳二进制，仅保留 HSDR/3B-Agent 与容器级元数据结论。

**本地磁盘实测证据锚点**：
- 实样文件 0 为 177,044 字节，magic cefaedfe 表明为 32 位 Mach-O，SHA-256 6ed282e6e54ccbec80b16bb39fbdf465576215a94ff1b7875fc8b28d29392fb6 与磁盘一致。
- bin_beh 命中 UPX 标记「This file is packed with the UPX executable packer hxxp://upx[.]sf[.]net」与 plist DOCTYPE。
- 除加壳标记外无明文行为串，AuthorizationExecuteWithPrivileges、LaunchDaemons、Reddit 死信箱及 Adobe Bundle ID 均不可静态复核。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称静态高敏行为命中 auth_privesc、launchd，但 ground_truth 仅见 UPX packer 标记与 plist DTD，二者无法复核。
- AuthorizationExecuteWithPrivileges 提权、LaunchDaemons 写入与 Reddit 死信箱寻址均属家族公开情报，本地加壳样本无明文证据。
- 原 MD 的 Bundle ID com.adobe.AAM.AdobeUpdaterInventoryFramework 与 LSUIElement 等字段未出现在 ground_truth 中，需完整解包后另证。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_a11y_domino_antirevoke`）
- **对应鸿蒙 PC 模拟目标**：黑4：模拟管理员提权成功后以 root 级后台守护常驻（对应 LaunchDaemons 不可轻易移除的防撤权形态）；鸿蒙 PC 侧以系统服务/自启动常驻 + 提权弹窗诱骗等价复现（无 root，用普通权限等价表达）
- **界面诱骗规格（UI 复现要素）**：载体：木马化 Adobe（Photoshop/CS）安装器（MD 标题 TrojanAdobeInstaller；[同族参考]）。[静态边界] UPX 加壳后唯一业务符号为 _system$UNIX2003，无界面资源明文；[同族参考] 运行时弹出系统管理员密码对话框（安装器要求授权安装守护进程），文案/按钮无法从静态字节还原；界面伪装 Adobe 安装程序图标与名称，诱导用户输入管理员密码

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 通过盗版/破解渠道分发木马化 Adobe 安装器（TrojanAdobeInstaller）；目标为 UPX 加壳的 i386 Mach-O，未签名
- Step 2 (身份伪装/绕过): 以 Adobe 安装器名义要求管理员授权；unsigned + UPX 加壳规避静态检测（runtimes=['UPX_PACKED']、hxxp://upx[.]sf[.]net 魔数实证）
- Step 3 (诱骗界面与交互): [同族参考] 运行后弹出系统管理员密码框（MD 既有解壳分析指向 AuthorizationExecuteWithPrivileges 授权路径），诱导用户输入管理员凭据
- Step 4 (关键系统API/命令调用): _system$UNIX2003 调 shell 执行 'launchctl load'/'launchctl start'（[实测字节] 字符串），将载荷注册为 Library/LaunchDaemons/ 系统级守护进程（[实测字节] 路径字符串）
- Step 5 (窃密/持久化/外传): LaunchDaemon root 持久化防撤权 + [同族参考] 以 Reddit 帖子为 C&C 接入 botnet，远程下发指令

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- _system$UNIX2003（唯一业务导入符号，system() 调用）
- high_value_strings：'launchctl load' / 'launchctl start' / 'Library/LaunchDaemons/'（自持久化路径实证）
- runtimes=['UPX_PACKED'] + urls=['hxxp://upx[.]sf[.]net'] + code_sig.signed=false（UPX 加壳且未签名）
- pt_dossier（archive_name_match，OS-148）：detected_static_signals=['PWD_DIALOG']，mapped_behaviors 含行为1A/行为4

> **静态 vs 动态边界诚实声明**：样本 UPX 加壳、仅 16 个符号，弹窗原文与 AuthorizationExecuteWithPrivileges 调用无法纯静态读出；管理员密码诱骗与 botnet 行为来自 MD 既有解壳分析 + iWorm 同族档案（archive_name_match，PWD_DIALOG），标注[同族参考]；launchctl/LaunchDaemons 持久化字符串与 _system 调用为静态实证
<!-- HARMONYOS_REPRO_END -->
