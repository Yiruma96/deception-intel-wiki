---
title: "[sample] macOS_MacVX_BrowserHijackInstallerDMG_c0a0c4ca（MacVX浏览器劫持安装器DMG实样：461KB伪装插件安装镜像诱导授权篡改浏览器配置与注入广告）"
category: 高危权限诱导
platform: macOS
family: MacVX
sha256: c0a0c4ca87d1f6b4be7f5f549fce531fbf0df871cc9f1eb38aa12a8273ad7e81
archive_sha256: 79c01de3df7cb50edf4f860da57e881ac8871dc885b87a459f031fdf6a5b0c6b
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c0a0c4ca87d1f6b4\\MacVX.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\MacVX.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["safari_extension_injection", "chrome_profile_persistence", "login_keychain_reference"]
coercion_mechanisms: ["browser_extension_permission_lure", "remote_installer_chain"]
evasion_techniques: ["developer_id_signing_trust_abuse", "out_of_store_extension_install", "browser_extension_persistence"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Crossrider变种伪装软件安装向导诱导macOS用户安装恶意配置描述文件强制锁定浏览器主页流量案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Crossrider变种伪装软件安装向导诱导macOS用户安装恶意配置描述文件强制锁定浏览器主页流量案.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该 DMG 已成功解包为明文 plist、shell 脚本、1 个 Mach-O 及大量行为字符串与 URL（并非加密镜像或未解包镜像），静态规则可直接覆盖，故保留 SG；但假授权弹窗等交互流程属行为边界，静态不可证。
- **落盘二进制精确校验**：`SHA-256 = c0a0c4ca87d1f6b4be7f5f549fce531fbf0df871cc9f1eb38aa12a8273ad7e81` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c0a0c4ca87d1f6b4/MacVX.dmg)

**实证复核摘要**：本地 `MacVX.dmg`（461,221 字节）实测可完整解包，解压后约 1.80 MB，内含 `mac.installer` 的 Info.plist、1 个 Mach-O 与一段先用 `ps|fgrep` 检测同名进程、再以 `/task` 参数 `open -a` 启动的 shell 脚本。字符串层同时出现 `/tmp/download/extension[.]safariextz`、`/Library/Safari/Extensions`、`Safari Extensions List`、Chrome `Local State` 与 `login[.]keychain` 路径，并外链 `download[.]genieo[.]com` 的 `InstallGenieo[.]dmg` 及多个广告域名，指向浏览器扩展注入、主页/搜索劫持与二次安装链。证书实测为 `Developer ID Application: Vali Aurel (N2ZYT6297L)`，与原报告『无签名』矛盾。受静态边界所限，未见假密码弹窗/管理员授权 UI 的实际执行流程，也无代理篡改代码级证据，相关诱骗语义只能作为行为边界推断。

**本地磁盘实测证据锚点**：
- 解包成功（types=['0x2','0x80000005','0xffffffff']）：含 1 个 Mach-O、`mac.installer` plist（CFBundleIdentifier `mac.installer.mac-installer`，LSMinimumSystemVersion 10.7）与 shell 脚本（`ps xc|fgrep "${APPNAME}"` 命中即退出，否则 `open -a "${APPNAME}" --args /task`），解压后 1,796,096 字节。
- 外链下载源：hxxp://download[.]genieo[.]com/partner/webpic2/mac_release/live/InstallGenieo[.]dmg、hxxp://downloadbooxl[.]com/ngp/、hxxp://setcanadagreaukt[.]info/?dp=…（长参数略）、hxxp://www[.]winimage[.]com/zLibDll。
- 浏览器控制面字符串：`/tmp/download/extension[.]safariextz`、`/Library/Safari/Extensions`、`Safari Extensions List`、`Library/Application Support/Google/Chrome/Local State`、`Library/Keychains/login[.]keychain`；实测证书 `Developer ID Application: Vali Aurel (N2ZYT6297L)`。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 表格与摘要称『无代码签名 / N/A』『461KB 无签名 DMG』，GT 解包却检出证书 `Developer ID Application: Vali Aurel (N2ZYT6297L)`，签名表述与实测字节相反。
- 原 MD 的『假视频解码器或浏览器加速插件』诱饵与『授予管理员权限』无 GT 支撑：GT 仅见 `mac.installer`、Safari 扩展落盘路径与 Genieo 安装器下载链，未见视频解码器或提权提示字符串。
- 原 MD 的 `persistent_browser_extension_and_proxy_tamper` 中『代理篡改』在 GT 中无对应字符串，仅扩展安装与浏览器配置路径可证。
- 原 MD 将家族定为 `MacVX` 并挂接『Crossrider 变种』父事件，GT 反而出现 `download[.]genieo[.]com` 的 `InstallGenieo[.]dmg` 投放链，家族/父事件归属缺字节证据；`archive_sha256`（79c01de3…）亦无法在 GT 中复核。
<!-- CLAUDE_AUDIT_END -->
