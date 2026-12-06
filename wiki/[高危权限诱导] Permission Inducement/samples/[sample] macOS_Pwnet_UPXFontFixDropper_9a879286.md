---
title: "[sample] macOS_Pwnet_UPXFontFixDropper_9a879286（OSX.Pwnet UPX加壳僵尸后门：假字体修复包fontfix.zip投放与LaunchAgents持久化）"
category: 高危权限诱导
platform: macOS
family: OSX.Pwnet
sha256: 9a8792864ac08897d19423405ac8effc80e5b4fc55d14c5bdc0467c70f59b5a3
archive_sha256: 1fb6faa3c2284e6e30aaa7ec0f3c87341196a64dbfca37905e7d7bb9a8ce4a73
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a8792864ac08897\com.dynamsoft.WebHelper"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Pwnet.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_font_fix_dropper
  - macos_launchagent_bot
coercion_mechanisms:
  - fake_missing_font_fix_package_lure
evasion_techniques:
  - upx_packed_adhoc_pwnednet_binary
  - remote_fontfix_zip_stage
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] PyStealer采用临时签名将macOS窃密应用捆绑包伪装成PDF文档诱导点击越过安全警告运行案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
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
