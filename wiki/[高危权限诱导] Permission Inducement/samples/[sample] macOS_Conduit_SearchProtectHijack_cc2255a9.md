---
title: "[sample] macOS_Conduit_SearchProtectHijack_cc2255a9（Conduit/VSearch SearchProtect.app：浏览器插件注入与主页/代理防恢复锁定）"
category: 高危权限诱导
platform: macOS
family: Conduit-VSearch
sha256: cc2255a9a04628830f095cb09aa66cf86a0b9068793a7a5d564a9c8d6258541d
archive_sha256: 8754c04e4848d2f37c90f24d30f1cda1329baaeb0d8c281fa80b648bd7b92076
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cc2255a9a0462883\SearchProtect"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Conduit (Trovi, VSearch).zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_browser_plugin_hijack
  - macos_proxy_and_search_lock
coercion_mechanisms:
  - bundled_freeware_installer_hijack
evasion_techniques:
  - npapi_browser_plugin_plus_watchdog_app
  - remote_autoupdate_config_endpoints
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
---

# [sample] macOS_Conduit_SearchProtectHijack_cc2255a9（Conduit/VSearch SearchProtect.app：浏览器插件注入与主页/代理防恢复锁定）

> **一句话画像**：大规模浏览器劫持家族 `Conduit / Trovi / VSearch` 实样（`Perion.SearchProtect` 277 KB + `ConduitNPAPIPlugin.plugin`）：以独立守护进程看护被篡改的浏览器搜索与代理配置防止用户恢复，并通过 `sp-autoupdate[.]spccint[.]com` 动态热更新劫持规则。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `cc2255a9a04628830f095cb09aa66cf86a0b9068793a7a5d564a9c8d6258541d` |
| 归档包 SHA-256 | `8754c04e4848d2f37c90f24d30f1cda1329baaeb0d8c281fa80b648bd7b92076` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `Conduit-VSearch` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `Conduit (Trovi, VSearch)/SearchProtect.app/Contents/MacOS/SearchProtect` / `277,956` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| Bundle ID / 名称 / 隐身标记 | `com.conduit.ConduitNPAPIPlugin` / `None` / `LSUIElement=None` |
| 静态高敏行为命中 | `app_data_harvest, browser_or_wallet_theft, dns_or_proxy_hijack` |
| 本地解包实体路径 | [SearchProtect](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/cc2255a9a0462883/SearchProtect) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cc2255a9a0462883\SearchProtect`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [Conduit (Trovi, VSearch).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Conduit%20(Trovi,%20VSearch).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Conduit (Trovi, VSearch).zip`) |
| 挂载主事件档案 | [[[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案]] |

## 2. 实际攻击手法与静态逆向实证

- **双组件看门狗架构实证**：同时包含 `ConduitNPAPIPlugin.plugin`（`CFBundlePackageType: BRPL`）与守护应用 `SearchProtect.app`（含 `PNunzip.sh` 与 5 个 `spccint[.]com`/`databssint[.]com` 远控配置端点）。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_browser_plugin_hijack, macos_proxy_and_search_lock`
  - 诱导/胁迫机制：`bundled_freeware_installer_hijack`
  - 规避与对抗特征：`npapi_browser_plugin_plus_watchdog_app, remote_autoupdate_config_endpoints`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验签名链真实性（区分无签名/ad-hoc 临时签名、灰产开发者 ID 签名或伪造 `com.apple.*` Bundle ID）、Mach-O/脚本高敏 API 组合（`osascript`、`dscl`、`AXIsProcessTrusted`、`AuthorizationExecuteWithPrivileges`、`TCC.db`、`Keychain`）及打包异常（`LSUIElement=True`、`Platypus`、扩展名与魔数错配）。
  - **HSDR（高敏行为识别）**：实时关联伪系统弹窗/提权进程树、Wi-Fi 代理与根证书注入、`LaunchAgents` 驻留、钥匙串/浏览器敏感路径批量读取及外传行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合弹窗文案（假系统设置、假不兼容报错、假缓存清理、假钱包更新）与调用进程真实签名主体进行跨模态核验，在保持良性系统工具误报率 `< 1%` 的同时精准截断诱导链。
