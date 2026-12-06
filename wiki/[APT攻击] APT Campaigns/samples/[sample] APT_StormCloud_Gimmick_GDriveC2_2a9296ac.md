---
title: "[sample] APT_StormCloud_Gimmick_GDriveC2_2a9296ac（Storm Cloud APT跨平台macOS后门Gimmick：Universal Fat+滥用Google Drive API作为隐蔽C2隧道）"
category: APT攻击
platform: macOS
family: Gimmick-StormCloud
sha256: 2a9296ac999e78f6c0bee8aca8bfa4d4638aa30d9c8ccc65124b1cbfc9caab5f
archive_sha256: 858ef82c0fe45f35293a46fdc460dfc868ab79443f8ecde0d01707415274b92f
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2a9296ac999e78f6\CorelDRAW"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Gimmick.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - apt_cloud_drive_c2_macos_backdoor
  - macos_launchagent_persistence
coercion_mechanisms:
  - targeted_office_utility_trojan_delivery
evasion_techniques:
  - google_drive_v2_v3_api_covert_c2
  - universal_fat_adhoc_mac_g_implant
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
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
