---
title: "[sample] macOS_RSPlug_FakeAppleCodecPlugin_2f60b7fe（OSX.RSPlug假视频解码插件：伪造com.apple标识与苹果版权并借postinstall劫持DNS）"
category: 高危权限诱导
platform: macOS
family: OSX.RSPlug
sha256: 2f60b7fe247ae87f2bace382d9ca08e5d67d6fdc426cd47b8469e758049db054
archive_sha256: 8a8fdadd483e16b31c6180439db9479cd0622e41720a13566b61ecc103420712
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2f60b7fe247ae87f\VerifiedDownloadPlugin"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\RSPlug.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_codec_pkg_installer
  - macos_postinstall_dns_hijack
coercion_mechanisms:
  - fake_video_codec_plugin_install_prompt
evasion_techniques:
  - forged_com_apple_bundle_id_and_copyright
  - self_deleting_perl_postinstall_script
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] OSX.SearchAwesome空壳磁盘映像诱导用户输入密码修改证书信任设置植入mitmproxy根证书劫持加密流量案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] macOS_RSPlug_FakeAppleCodecPlugin_2f60b7fe（OSX.RSPlug假视频解码插件：伪造com.apple标识与苹果版权并借postinstall劫持DNS）

> **一句话画像**：macOS 历史上首个大规模 DNS 劫持木马 `OSX.RSPlug` 实样（`Mozillaplug.plugin / VerifiedDownloadPlugin`，24.5 KB）：在 `Info.plist` 公然伪造 **`CFBundleIdentifier=com.apple.verifieddownloadplugin`** 及 `Copyright © 2006 Apple Computer Inc.`，并以 `postinstall` 脚本运行 Perl `sendreq` 篡改 DNS 后自删痕迹。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `2f60b7fe247ae87f2bace382d9ca08e5d67d6fdc426cd47b8469e758049db054` |
| 归档包 SHA-256 | `8a8fdadd483e16b31c6180439db9479cd0622e41720a13566b61ecc103420712` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.RSPlug` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `RSPlug/A/Library/Internet Plug-Ins/Mozillaplug.plugin/Contents/MacOS/VerifiedDownloadPlugin` / `24,584` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `无签名` (`id=N/A`) |
| Bundle ID / 名称 / 隐身标记 | `com.apple.verifieddownloadplugin` / `Verified RaaaoveSupa Plugin` / `LSUIElement=None` |
| 静态高敏行为命中 | `installer_or_dmg_wrapper` |
| 本地解包实体路径 | [VerifiedDownloadPlugin](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2f60b7fe247ae87f/VerifiedDownloadPlugin) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2f60b7fe247ae87f\VerifiedDownloadPlugin`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [RSPlug.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/RSPlug.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\RSPlug.zip`) |
| 挂载主事件档案 | [[[事件] OSX.SearchAwesome空壳磁盘映像诱导用户输入密码修改证书信任设置植入mitmproxy根证书劫持加密流量案]] |

## 2. 实际攻击手法与静态逆向实证

- **系统版权伪造 + 阅后即焚 `postinstall` 实证**：`postinstall` 原文仅 4 行（执行 `/usr/bin/perl "$path/sendreq"` 后立即 `rm -rf`）；`Info.plist` 却混入异常名称 `Verified RaaaoveSupa Plugin` 与伪造 Apple 版权声明，静态元数据异常显著。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_codec_pkg_installer, macos_postinstall_dns_hijack`
  - 诱导/胁迫机制：`fake_video_codec_plugin_install_prompt`
  - 规避与对抗特征：`forged_com_apple_bundle_id_and_copyright, self_deleting_perl_postinstall_script`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
