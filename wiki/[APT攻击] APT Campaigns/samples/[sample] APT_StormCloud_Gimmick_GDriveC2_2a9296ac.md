---
title: "[sample] APT_StormCloud_Gimmick_GDriveC2_2a9296ac（Storm Cloud APT跨平台macOS后门Gimmick：Universal Fat+滥用Google Drive API作为隐蔽C2隧道）"
category: APT攻击
platform: macOS
family: Gimmick-StormCloud
sha256: 2a9296ac999e78f6c0bee8aca8bfa4d4638aa30d9c8ccc65124b1cbfc9caab5f
archive_sha256: 858ef82c0fe45f35293a46fdc460dfc868ab79443f8ecde0d01707415274b92f
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2a9296ac999e78f6\\CorelDRAW"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Gimmick.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_backdoor_implant", "legit_cloud_api_c2_abuse"]
coercion_mechanisms: ["trojanized_office_utility_masquerade"]
evasion_techniques: ["google_drive_dead_drop_c2", "trash_api_trace_cleanup", "public_ip_lookup_via_apnic"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5：在鸿蒙 PC 上侧载伪装成 CorelDRAW 图形工具的应用，后台静默驻留，用系统云盘 API（替代 Google Drive）做隐蔽 C2，定时上传窃取文件并清理痕迹。"
---
# [sample] APT_StormCloud_Gimmick_GDriveC2_2a9296ac（Storm Cloud APT跨平台macOS后门Gimmick：Universal Fat+滥用Google Drive API作为隐蔽C2隧道）

> **一句话画像**：Volexity 披露的 **Storm Cloud APT** 跨平台 macOS 后门 `Gimmick` 实样（730 KB Universal Fat ad-hoc，`codesign_id=mac_g-...`）：完全不自建可疑 C2 域名，直接经 APNIC 获取本机外网 IP 后全量寄生合法 **Google Drive API（`googleapis[.]com/drive/v3/files/`、`v2/files/trash`）**收发指令、回传窃密文档并自动清理回收站痕迹。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `2a9296ac999e78f6c0bee8aca8bfa4d4638aa30d9c8ccc65124b1cbfc9caab5f` |
| 归档包 SHA-256 | `858ef82c0fe45f35293a46fdc460dfc868ab79443f8ecde0d01707415274b92f` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `Gimmick-StormCloud` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `Gimmick/CorelDRAW` / `730,896` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=mac_g-555549445cd8df8d99113f7e80441e2f666a6787`) |
| 静态高敏行为命中 | `launchd, remote_fetch, wallet_browser` |
| 本地解包实体路径 | [CorelDRAW](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2a9296ac999e78f6/CorelDRAW) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2a9296ac999e78f6\CorelDRAW`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [Gimmick.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Gimmick.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Gimmick.zip`) |
| 挂载主事件档案 | [[[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门]] |

## 2. 实际攻击手法与静态逆向实证

- **合法云盘 API 零可疑域名 C2 实证**：与 Wave 12 `SysJoker` 同样滥用 Google Drive 隐蔽通信，证明单纯基于网络域名的检测对云盘寄生型 APT 无效，必须依靠端侧进程行为审计（非官方无签名二进制频繁读写云盘 API + LaunchAgents）。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_cloud_drive_c2_macos_backdoor, macos_launchagent_persistence`
  - 诱导/胁迫机制：`targeted_office_utility_trojan_delivery`
  - 规避与对抗特征：`google_drive_v2_v3_api_covert_c2, universal_fat_adhoc_mac_g_implant`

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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该 Universal Fat Mach-O 含大量明文行为字符串且 bin_certs 为空，无签名/ad-hoc 状态本身可由 SG 静态签名核验层稳定判定，故保留。
- **落盘二进制精确校验**：`SHA-256 = 2a9296ac999e78f6c0bee8aca8bfa4d4638aa30d9c8ccc65124b1cbfc9caab5f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2a9296ac999e78f6/CorelDRAW)

**实证复核摘要**：730,896 字节 Universal Fat Mach-O 的明文行为字符串可读，bin_beh 实证其滥用 Google Drive v2/v3 API 作为 C2 收发通道、经 APNIC 查询外网 IP，并链接 Security.framework。原报告的 LaunchAgent 持久化与 launchd/wallet_browser 静态命中在该载荷行为字符串中未见对应证据。本样本可字节核验为 macOS 后门植入体，但其持久化机制描述与父事件归属需按实测重写。

**本地磁盘实测证据锚点**：
- 实测 730,896 字节 Mach-O Universal Fat（magic cafebabe00000002），SHA-256 2a9296ac… 与原 MD 一致，bin_certs 为空即无有效签名链
- 字符串层内嵌 hxxps://www[.]googleapis[.]com/drive/v2/files/trash 及 v3 files 查询/下载/上传多组端点，构建以合法 Google Drive API 为通道的 C2 收发与痕迹清理逻辑
- 含 `curl -o %s hxxp://cgi1[.]apnic[.]net/cgi-bin/my-ip[.]php --connect-timeout 10 -m 20` 用于获取本机外网 IP，并链接 /System/Library/Frameworks/Security[.]framework 具备钥匙串访问能力

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称静态命中 launchd、macos_launchagent_persistence，但 ground_truth 的 bin_beh 中未见任何 /Library/LaunchAgents 或 launchd 相关字符串，持久化机制缺实证
- bin_beh 中亦无 wallet_browser 类钱包/浏览器窃密字符串，原 MD 的『静态高敏行为命中 launchd, remote_fetch, wallet_browser』无法逐项验证
- parent_event 挂载至 SysJoker 母页，而本样本家族为 Gimmick/Storm Cloud，属跨家族误挂载
- archive_sha256 858ef82c… 未被 ground_truth 覆盖核验
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`rat_loader_dropper`）
- **对应鸿蒙 PC 模拟目标**：黑5：在鸿蒙 PC 上侧载伪装成 CorelDRAW 图形工具的应用，后台静默驻留，用系统云盘 API（替代 Google Drive）做隐蔽 C2，定时上传窃取文件并清理痕迹。
- **界面诱骗规格（UI 复现要素）**：载体：伪装为 CorelDRAW 办公图形工具的 Universal Fat 二进制（本地路径名 CorelDRAW）；无诱骗弹窗——静态未见对话框 API 或相关文案，安装后即静默。持久化文件 com.CorelDRAW.va.plist 冒充正版组件。[实测字节]

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 730,896 字节 Universal Fat Mach-O，以 CorelDRAW 命名伪装图形设计工具投递给目标用户。
- Step 2 (身份伪装/绕过): ad-hoc 签名 signing_id＝mac_g-555549445cd8df8d99113f7e80441e2f666a6787；持久化 plist 命名 com.CorelDRAW.va，冒充正版 CorelDRAW 组件降低排查怀疑。
- Step 3 (诱骗界面与交互): 静态无 UI 诱骗（无弹窗符号/字符串），以「办公工具即开即用」降低戒心，运行后无可感知窗口。
- Step 4 (关键系统API/命令调用): _system/_popen 实测执行 shell；经 launchctl load/unload -w 写入 Library/LaunchDaemons 与 Library/LaunchAgents 实现持久化；AES128DecryptWithKey:decryptData: 解密配置；JSONObjectWithData:options:error: 解析 Drive API 响应。
- Step 5 (窃密/持久化/外传): 滥用 Google Drive v2/v3 API（files 列举/上传/回收站）作死信箱 C2，checkDriveFailUploadTask/startTimerUploadDrive 定时上传，经 cgi1.apnic.net 查询公网 IP 做主机指纹，下发指令由 httpDownFile:resultBlock: 落地。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- high_value_strings 实测：Library/LaunchDaemons/com[.]CorelDRAW[.]va[.]plist、Library/LaunchAgents/com[.]CorelDRAW[.]va[.]plist、launchctl load/unload -w %s
- ObjC 方法实测：AES128DecryptWithKey:decryptData:、uploadFileWithCreds:item:succed:fail:、checkDriveFailUploadTask、startTimerUploadDrive、_drive_accessToken
- URLs 实测：hxxps://www[.]googleapis[.]com/drive/v3/files、hxxps://www[.]googleapis[.]com/upload/drive/v3/files?uploadType=multipart、hxxp://cgi1[.]apnic[.]net/cgi-bin/my-ip[.]php
- LC_SYMTAB 导入 _system/_popen/_sysctl/_sysctlbyname；signing_id＝mac_g-555549445cd8df8d99113f7e80441e2f666a6787（ad-hoc）

> **静态 vs 动态边界诚实声明**：持久化、云 C2、加解密与外传逻辑全部由明文字符串与 ObjC 方法字节直证；该二进制本身无诱骗弹窗，诱饵阶段（CorelDRAW 伪装）依据文件名与 StormCloud 家族报告，属行为边界补充。
<!-- HARMONYOS_REPRO_END -->
