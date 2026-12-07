---
title: "[sample] macOS_RSPlug_FakeAppleCodecPlugin_2f60b7fe（OSX.RSPlug假视频解码插件：伪造com.apple标识与苹果版权并借postinstall劫持DNS）"
category: 高危权限诱导
platform: macOS
family: OSX.RSPlug
sha256: 2f60b7fe247ae87f2bace382d9ca08e5d67d6fdc426cd47b8469e758049db054
archive_sha256: 8a8fdadd483e16b31c6180439db9479cd0622e41720a13566b61ecc103420712
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2f60b7fe247ae87f\\VerifiedDownloadPlugin"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\RSPlug.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_plugin_binary_masquerade", "unsigned_fat_macho"]
coercion_mechanisms: ["fake_codec_plugin_install_lure"]
evasion_techniques: ["no_code_signature", "trusted_plugin_naming_masquerade", "universal_fat_binary"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实测 bin_beh 为空：既没有明文行为字符串，也没有证书链，因此静态文本特征不足以支撑 SG 层，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 2f60b7fe247ae87f2bace382d9ca08e5d67d6fdc426cd47b8469e758049db054` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2f60b7fe247ae87f/VerifiedDownloadPlugin)

**实证复核摘要**：本地取证仅落盘 24,584 字节的裸 `VerifiedDownloadPlugin` Mach-O Fat 二进制（魔数 `cafebabe00000002`、无证书链），行为字符串抽取结果为空，Info.plist 伪造 com.apple 标识、苹果版权声明与 postinstall Perl 篡改 DNS 等关键叙事均无法在本批字节取证中复核。基于零信任原则，该样本可观测面仅止于文件身份与家族级背景，属不透明二进制边界，应改写报告为仅保留经字节核验的身份事实，并诚实剔除缺乏字节支撑的 SG 层与脚本行为细节。

**本地磁盘实测证据锚点**：
- 磁盘实测 `VerifiedDownloadPlugin` 体积 24,584 字节、SHA-256 `2f60b7fe…9db054`，文件头魔数 `cafebabe00000002` 证实为 Mach-O 通用（Fat）二进制。
- `bin_certs` 为空数组，样本不含任何代码签名证书链。
- `bin_beh` 行为字符串抽取结果为空，本地取证 JSON 中不存在任何明文 URL、命令或敏感路径 IOC。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称样本内 Info.plist 伪造 `CFBundleIdentifier=com.apple.verifieddownloadplugin` 与苹果版权，但 ground_truth 无任何 plist 或归档解包数据，无法核验。
- 原 MD 称 postinstall Perl `sendreq` 脚本篡改 DNS 并自删痕迹，ground_truth 仅存裸插件二进制（24,584 字节）、bin_beh 为空，该行为链无字节支撑。
- 原 MD 的 `installer_or_dmg_wrapper` 静态高敏命中在 ground_truth 的 bin_beh 中无对应项，`LSUIElement` 等字段亦无实测来源。
- 原 MD 将 SG 列入 solvable_layers，但实测零明文行为字符串，不满足 SG 静态层提取前提；E8 分类字段缺失问题未解决。
<!-- CLAUDE_AUDIT_END -->
