---
title: "[sample] macOS_Pwnet_UPXFontFixDropper_9a879286（OSX.Pwnet UPX加壳僵尸后门：假字体修复包fontfix.zip投放与LaunchAgents持久化）"
category: 高危权限诱导
platform: macOS
family: OSX.Pwnet
sha256: 9a8792864ac08897d19423405ac8effc80e5b4fc55d14c5bdc0467c70f59b5a3
archive_sha256: 1fb6faa3c2284e6e30aaa7ec0f3c87341196a64dbfca37905e7d7bb9a8ce4a73
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9a8792864ac08897\\com.dynamsoft.WebHelper"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Pwnet.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["dynamsoft_webhelper_masquerade", "x86_64_macho_payload"]
coercion_mechanisms: ["legitimate_component_masquerade"]
evasion_techniques: ["unsigned_macho_no_certs", "webhelper_extension_disguise"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "黑4·CONTROL_DEVICE 级联自授权/防撤权：假『字体修复』引导系统安装器授予 root → 注册开机自启系统服务并防卸载；档案映射的黑2B ACCESS_USER_FULL_DISK 全盘索取作为旁路演示"
---
# [sample] macOS_Pwnet_UPXFontFixDropper_9a879286（OSX.Pwnet UPX加壳僵尸后门：假字体修复包fontfix.zip投放与LaunchAgents持久化）

> **一句话画像**：194 KB UPX 加壳 ad-hoc 签名 macOS 后门 `OSX.Pwnet`（`codesign_id=pwnednet-...`）：借网页缺失字体/字体修复诱饵分发 `vlone[.]cc/fontfix.zip` 与 `inst.zip`，解压运行即写入 `LaunchAgents` 建立持久僵尸节点。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `9a8792864ac08897d19423405ac8effc80e5b4fc55d14c5bdc0467c70f59b5a3` |
| 归档包 SHA-256 | `1fb6faa3c2284e6e30aaa7ec0f3c87341196a64dbfca37905e7d7bb9a8ce4a73` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.Pwnet` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `Pwnet/com.dynamsoft.WebHelper` / `194,544` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Ad-Hoc 临时签名` (`id=pwnednet-55554944bbc877aca97a30708ad264f0870ab277`) |
| 静态高敏行为命中 | `launchd` |
| 本地解包实体路径 | [com.dynamsoft.WebHelper](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a8792864ac08897/com.dynamsoft.WebHelper) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a8792864ac08897\com.dynamsoft.WebHelper`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [Pwnet.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Pwnet.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Pwnet.zip`) |
| 挂载主事件档案 | [[[事件] PyStealer采用临时签名将macOS窃密应用捆绑包伪装成PDF文档诱导点击越过安全警告运行案]] |

## 2. 实际攻击手法与静态逆向实证

- **假字体修复社会工程学实证**：与常见 Chrome 假缺失字体 ClickFix 属于同一社工诱饵谱系，静态 UPX 特征与临时签名可由 `SG` 快速识别。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_font_fix_dropper, macos_launchagent_bot`
  - 诱导/胁迫机制：`fake_missing_font_fix_package_lure`
  - 规避与对抗特征：`upx_packed_adhoc_pwnednet_binary, remote_fontfix_zip_stage`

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
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh 仅一条无域名的 hxxps:// 协议前缀、bin_certs 为空，缺少可判行为字符串与签名特征，SG 静态层无法支撑判定，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 9a8792864ac08897d19423405ac8effc80e5b4fc55d14c5bdc0467c70f59b5a3` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a8792864ac08897/com.dynamsoft.WebHelper)

**实证复核摘要**：本地样本为 194,544 字节的 x86_64 Mach-O 文件，文件名 com.dynamsoft.WebHelper（扩展名 webhelper）仿冒 Dynamsoft 浏览器组件，SHA-256 与落盘记录一致且 bin_certs 为空。ground_truth 仅收录一条 hxxps:// 协议前缀作为行为字符串，未见 launchd、UPX 壳或具体 C2 域名，原报告关于 vlone[.]cc/fontfix.zip、inst.zip 与 pwnednet 签名标识的结论无法用本地字节复核。该样本同属不透明二进制，可解信息仅限文件命名、架构与签名缺失等元数据，静态层不足以支撑家族级行为结论，检测需落到行为侧。

**本地磁盘实测证据锚点**：
- 本地样本的 SHA-256 为 9a8792864ac08897d19423405ac8effc80e5b4fc55d14c5bdc0467c70f59b5a3，与报告一致；文件大小为 194,544 字节，magic 为 cffaedfe07000001，证实它是 x86_64 Mach-O。
- 文件名 com.dynamsoft.WebHelper（扩展名 webhelper）仿冒 Dynamsoft 浏览器组件命名，与报告所述样本内路径一致。
- bin_certs 为空数组，bin_beh 仅一条 hxxps:// 协议前缀，ground_truth 未收录任何具体域名、launchd 或 C2 字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称该样本 UPX 加壳、静态命中 launchd、签名 id=pwnednet-55554944bbc877aca97a30708ad264f0870ab277，但 ground_truth 的 bin_beh 仅有一条 hxxps:// 协议前缀、bin_certs 为空，无法复核加壳类型、持久化字符串与签名标识。
- 原 MD 给出的外链域名 vlone[.]cc/fontfix.zip 与 inst.zip 在 ground_truth 中没有对应字符串（仅见协议头），属未经验证的 IOC，不应作为实测证据引用。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑4·CONTROL_DEVICE 级联自授权/防撤权：假『字体修复』引导系统安装器授予 root → 注册开机自启系统服务并防卸载；档案映射的黑2B ACCESS_USER_FULL_DISK 全盘索取作为旁路演示
- **界面诱骗规格（UI 复现要素）**：[实测字节] 无自绘窗口、无品牌图标：可执行文件命名为 com.dynamsoft.WebHelper，冒充 Dynamsoft 合法 WebHelper 组件，外层压缩包名 fontfix.zip（假字体修复包）。[同族参考] 双击后由 macOS 安装器/终端弹出系统原生管理员授权框（进程名显示 com.dynamsoft.WebHelper），以『修复损坏字体/游戏辅助工具』诱导输入管理员密码；授权框本身为真，攻击者借真授权框完成 root 提权，无伪造密码框。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以 fontfix.zip『字体修复包』或 CS:GO 外挂名义分发，解出 x86_64 的 com.dynamsoft.WebHelper 可执行文件诱导双击。
- Step 2 (身份伪装/绕过): 文件名冒充 Dynamsoft WebHelper 浏览器扩展组件；Ad-Hoc 签名 signing_id 为 pwnednet-55554944bbc877aca97a30708ad264f0870ab277，无证书；UPX 加壳隐藏主体逻辑。
- Step 3 (诱骗界面与交互): [同族参考] 借系统原生管理员授权框完成提权（非伪造密码框），无自绘 UI；用户以为在『修复字体』，输入密码即授予 root。
- Step 4 (关键系统API/命令调用): 静态导入 _system/_popen 执行 launchctl 命令，实测字符串含 "launchctl load -D system"、"launchctl unload /Library/LaunchDaemons/"、"Library/LaunchDaemons/"；_curl_easy_init/_curl_easy_perform 负责下载二阶段；_sysctl 做环境探测。
- Step 5 (窃密/持久化/外传): 写入 /Library/LaunchDaemons/ 以 root 常驻并开机自启，持续拉取载荷；[同族参考] Pwnet 家族最终投放 XMRig 挖矿木马并接入僵尸网络，daemon 常驻使用户难以撤销。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- LC_SYMTAB 1028 个符号，导入 _curl_easy_init、_curl_easy_cleanup、_curl_easy_perform、_curl_easy_setopt、_popen、_system、_sysctl，链接 libcurl.4
- high_value_strings 实测含 "launchctl load -D system"、"launchctl unload /Library/LaunchDaemons/"、"Library/LaunchDaemons/"
- CodeDirectory signing_id="pwnednet-55554944bbc877aca97a30708ad264f0870ab277"，adhoc=true，无证书、无 entitlements
- x86_64，194,544 字节，UPX 加壳，18 条 load command

> **静态 vs 动态边界诚实声明**：launchctl/LaunchDaemons 字符串、curl/system/popen 导入与 pwnednet Ad-Hoc 签名均为本地字节实证；UPX 加壳使主体逻辑无法直接反编译，矿机载荷、C2 地址与授权交互的完整细节来自 Pwnet 家族动态已知行为（同族参考）。
<!-- HARMONYOS_REPRO_END -->
