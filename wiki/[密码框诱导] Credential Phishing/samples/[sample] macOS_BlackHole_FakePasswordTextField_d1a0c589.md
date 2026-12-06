---
title: "[sample] macOS_BlackHole_FakePasswordTextField_d1a0c589（OSX.BlackHole/Musminim 4.8MB远控：伪造Password输入窗与屏幕/按键监控）"
category: 密码框诱导
platform: macOS
family: OSX.BlackHole
sha256: d1a0c589b3ac33626d47156aaa938be92ba3d6f889de5a6f62d4afe0ac2cf65a
archive_sha256: 678119c8a631a7a0f7af2c9a26bcf12cb3e549f9a8069f08f428f64fa24d219f
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d1a0c589b3ac3362\BlackHole"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BlackHole (Musminim).zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_custom_password_textfield_dialog
  - macos_screen_and_key_capture
coercion_mechanisms:
  - remote_triggered_fake_password_dialog_lure
evasion_techniques:
  - 4_8mb_universal_fat_unsigned_rat
solvable_layers:
  - SG
  - HSDR
  - page-tagger
parent_event: "[事件] OSX-ColdRoot伪装文档图标并弹系统密码框窃取辅助功能权限.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] macOS_BlackHole_FakePasswordTextField_d1a0c589（OSX.BlackHole/Musminim 4.8MB远控：伪造Password输入窗与屏幕/按键监控）

> **一句话画像**：4.83 MB Universal Fat 远控木马 `OSX.BlackHole (Musminim)` 实样：支持远控按需弹出自定义 `Password` TextField 密码框诱导受害者输入系统口令，同步具备屏幕抓取与键盘监控能力。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `d1a0c589b3ac33626d47156aaa938be92ba3d6f889de5a6f62d4afe0ac2cf65a` |
| 归档包 SHA-256 | `678119c8a631a7a0f7af2c9a26bcf12cb3e549f9a8069f08f428f64fa24d219f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `OSX.BlackHole` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `BlackHole (Musminim)/BlackHole` / `4,831,572` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `screen_key_cap` |
| 本地解包实体路径 | [BlackHole](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d1a0c589b3ac3362/BlackHole) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d1a0c589b3ac3362\BlackHole`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [BlackHole (Musminim).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/BlackHole%20(Musminim).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BlackHole (Musminim).zip`) |
| 挂载主事件档案 | [[[事件] OSX-ColdRoot伪装文档图标并弹系统密码框窃取辅助功能权限]] |

## 2. 实际攻击手法与静态逆向实证

- **按需远控弹假密码框特征**：二进制检出 `Password.Get`/`Password.Set<TextField>` 自定义口令窗控件与 `screen_key_cap` 监控能力。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_custom_password_textfield_dialog, macos_screen_and_key_capture`
  - 诱导/胁迫机制：`remote_triggered_fake_password_dialog_lure`
  - 规避与对抗特征：`4_8mb_universal_fat_unsigned_rat`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。
