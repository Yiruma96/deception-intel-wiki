---
title: "[sample] macOS_MacVX_BrowserHijackInstallerDMG_c0a0c4ca（MacVX浏览器劫持安装器DMG实样：461KB伪装插件安装镜像诱导授权篡改浏览器配置与注入广告）"
category: 高危权限诱导
platform: macOS/DMG
family: MacVX
sha256: c0a0c4ca87d1f6b4be7f5f549fce531fbf0df871cc9f1eb38aa12a8273ad7e81
archive_sha256: 79c01de3df7cb50edf4f860da57e881ac8871dc885b87a459f031fdf6a5b0c6b
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c0a0c4ca87d1f6b4\MacVX.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacVX.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_extension_installer_dmg
  - macos_browser_profile_hijack
coercion_mechanisms:
  - fake_video_codec_or_browser_helper_install_lure
evasion_techniques:
  - 461kb_unsigned_dmg_dropper
  - persistent_browser_extension_and_proxy_tamper
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Crossrider变种伪装软件安装向导诱导macOS用户安装恶意配置描述文件强制锁定浏览器主页流量案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_MacVX_BrowserHijackInstallerDMG_c0a0c4ca（MacVX浏览器劫持安装器DMG实样：461KB伪装插件安装镜像诱导授权篡改浏览器配置与注入广告）

> **一句话画像**：macOS 浏览器劫持家族 **`MacVX`** 实样 `MacVX.dmg`（461.2 KB 无签名 DMG）：常借假视频解码器或浏览器加速插件诱骗用户挂载安装并授予管理员/浏览器配置修改权限，随后静默向 Safari/Chrome/Firefox 注入劫持扩展并篡改主页与搜索流量，甚至为后续凭证钓鱼与中间人广告提供跳板。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `c0a0c4ca87d1f6b4be7f5f549fce531fbf0df871cc9f1eb38aa12a8273ad7e81` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `MacVX` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `MacVX/MacVX.dmg` / `DMG` / `461,221` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [MacVX.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c0a0c4ca87d1f6b4/MacVX.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c0a0c4ca87d1f6b4\MacVX.dmg`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [MacVX.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/MacVX.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacVX.zip`) |
| 挂载主事件档案 | [[[事件] Crossrider变种伪装软件安装向导诱导macOS用户安装恶意配置描述文件强制锁定浏览器主页流量案]] |

## 2. 实际攻击手法与静态逆向实证

- **浏览器控制面持久化诱导**：不同于一次性窃密后退出的 Stealer，`MacVX` 重点夺取浏览器扩展与搜索流量入口，证明 macOS 高危诱导不仅针对 Keychain，也长期覆盖浏览器配置控制面。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_extension_installer_dmg, macos_browser_profile_hijack`
  - 诱导/胁迫机制：`fake_video_codec_or_browser_helper_install_lure`
  - 规避与对抗特征：`461kb_unsigned_dmg_dropper, persistent_browser_extension_and_proxy_tamper`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截无 Apple 公证且伪装解码器/插件的 460 KB 级 DMG 安装包。
  - **HSDR（高敏行为识别）**：阻断非浏览器自身进程静默修改 Chrome/Safari 扩展目录、强制策略或安装恶意配置描述文件。
  - **3B-Agent**：识破“缺少解码器/浏览器插件”类网页弹窗引导下载 DMG 的经典诱骗。
