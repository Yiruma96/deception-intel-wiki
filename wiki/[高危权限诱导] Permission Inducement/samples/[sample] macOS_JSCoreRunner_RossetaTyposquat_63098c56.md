---
title: "[sample] macOS_JSCoreRunner_RossetaTyposquat_63098c56（JSCoreRunner临时签名Universal Fat劫持器：codesign_id拼写混淆RossetaInfra冒充Apple Rosetta）"
category: 高危权限诱导
platform: macOS
family: OSX.JSCoreRunner
sha256: 63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c
archive_sha256: 33acf49d12ef79692884623903192393fc970ee76063fc7d8a3430fa900115be
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\63098c56b112c405\63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\JSCoreRunner.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_apple_rosetta_typosquat_implant
  - macos_browser_search_hijack
coercion_mechanisms:
  - fake_system_runtime_helper_disguise
evasion_techniques:
  - adhoc_codesign_id_rossetainfra_typosquat
  - universal_fat_native_search_redirector
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
---

# [sample] macOS_JSCoreRunner_RossetaTyposquat_63098c56（JSCoreRunner临时签名Universal Fat劫持器：codesign_id拼写混淆RossetaInfra冒充Apple Rosetta）

> **一句话画像**：156 KB Universal Fat 临时签名浏览器劫持件 `JSCoreRunner`：将代码签名标识符刻意拼写混淆为 **`RossetaInfra`**（漏拼 `t`、双写 `s`，视觉高度贴近苹果官方转译层 Rosetta），植入后拦截并重写浏览器搜索查询链（`/search?utn=%s&q=`）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c` |
| 归档包 SHA-256 | `33acf49d12ef79692884623903192393fc970ee76063fc7d8a3430fa900115be` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.JSCoreRunner` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `JSCoreRunner/63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c` / `156,544` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=RossetaInfra`) |
| 本地解包实体路径 | [63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/63098c56b112c405/63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\63098c56b112c405\63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [JSCoreRunner.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/JSCoreRunner.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\JSCoreRunner.zip`) |
| 挂载主事件档案 | [[[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案]] |

## 2. 实际攻击手法与静态逆向实证

- **macOS `codesign_id` 级拼写仿冒实证**：与 Android 侧 `Acccessibility`/`Accessiblility` 同理，攻击者在 macOS 签名元数据层同样采用微拼写差异伪装系统核心基础设施。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_apple_rosetta_typosquat_implant, macos_browser_search_hijack`
  - 诱导/胁迫机制：`fake_system_runtime_helper_disguise`
  - 规避与对抗特征：`adhoc_codesign_id_rossetainfra_typosquat, universal_fat_native_search_redirector`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。
