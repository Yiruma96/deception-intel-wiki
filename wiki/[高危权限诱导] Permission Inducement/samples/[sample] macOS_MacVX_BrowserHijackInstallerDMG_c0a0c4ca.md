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
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "黑5 侧载 + 类4 控制：鸿蒙 PC 用 HAP 侧载复刻「浏览器插件安装向导」，向导内诱导安装扩展/配置并锁定浏览器主页与搜索引擎，随后读取鸿蒙 Asset Store（对应 macOS 钥匙串）与浏览器历史库；配合自定义「主页锁定」演示页展示防撤权效果，并用安装后 Ability 重启任务（等价 open -a \"${APPNAME}\" --args /task）"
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

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：黑5 侧载 + 类4 控制：鸿蒙 PC 用 HAP 侧载复刻「浏览器插件安装向导」，向导内诱导安装扩展/配置并锁定浏览器主页与搜索引擎，随后读取鸿蒙 Asset Store（对应 macOS 钥匙串）与浏览器历史库；配合自定义「主页锁定」演示页展示防撤权效果，并用安装后 Ability 重启任务（等价 open -a "${APPNAME}" --args /task）
- **界面诱骗规格（UI 复现要素）**：窗口载体：461KB DMG 磁盘映像，has_bg_image=true（内建背景图，实测），内含安装器 app「mac.installer」（bundle_id=mac.installer.mac-installer，executable=mac.installer 实测）。伪装：以「浏览器插件/软件安装向导」面貌出现，图标与背景图营造正规安装程序观感。逐字文案：[同族参考 / 父事件 Crossrider 变种] 向导提示「点击 Install 以启用插件」「需要授权浏览器扩展并接受配置变更才能继续」，引导用户确认安装 Safari/Chrome 扩展与配置描述文件，随后将主页与默认搜索锁定为攻击者地址。按钮设计：Install / Continue / 允许 / 下一步，无取消出口 [同族参考]。可字节复现部分：背景图存在；安装后脚本以 open -a "${APPNAME}" --args /task 重启任务；安装器导入 SecKeychainFindGenericPassword / SecKeychainItemCopyContent 读取钥匙串、sqlite3 直接操作浏览器配置库、ZipArchive UnzipOpenFile:Password: 解压内置载荷

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 用户下载 MacVX.dmg 并挂载，运行内层 mac.installer（bundle mac.installer.mac-installer），开始安装向导
- Step 2 (身份伪装/绕过): 安装器带开发者 ID 签名（developer_id_signing_trust_abuse），借「已签名安装程序」外观降低 Gatekeeper 戒心；扩展走出商店安装路径（out_of_store_extension_install）
- Step 3 (诱骗界面与交互): 向导诱导用户安装浏览器插件/配置描述文件并授权扩展权限，宣称「必须安装后才能正常浏览」，实为篡改主页/搜索引擎并注入广告
- Step 4 (关键系统API/命令调用): api_symbols 实测含 _SecKeychainFindGenericPassword / _SecKeychainItemCopyContent / __Z13keychain_openPKc 读取钥匙串；_NSTask、_system 执行命令；_sqlite3_open/_sqlite3_exec 增删浏览器库记录；_zipOpenNewFileInZip 系列打包外传；__Z21do_password_item_saveP24OpaqueSecKeychainItemRefPKc 及 SecKeychainItemCreateFromContent/Delete 写入或清除钥匙串项
- Step 5 (窃密/持久化/外传): 安装后脚本实测执行 ps xc|fgrep "${APPNAME}" 判活并 open -a "${APPNAME}" --args /task 以 /task 参数拉起常驻任务；通过浏览器扩展持久化与配置锁定实现防撤权，持续劫持流量与广告注入 [家族/父事件参考]

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- inner_machos api_symbols 实测：_SecKeychainFindGenericPassword / _SecKeychainItemCopyContent / _SecKeychainItemCreateFromContent / _SecKeychainItemDelete / __Z13keychain_openPKc（钥匙串读取-写入-清除全链路）
- api_symbols 实测：_NSTask / _system / _sqlite3_open / _sqlite3_exec / _sysctl / _dlopen / _zipOpenNewFileInZip3 及 ObjC 方法 -[ZipArchive UnzipOpenFile:Password:]（命令执行 + 浏览器库操作 + 带密码解压）
- dmg.scripts 实测安装后脚本：ps xc|fgrep "${APPNAME}" > /dev/null && exit 0；否则 open -a "${APPNAME}" --args /task
- Info.plist 实测：bundle_id=mac.installer.mac-installer / bundle_name=mac.installer / executable=mac.installer；dmg.has_bg_image=true

> **静态 vs 动态边界诚实声明**：安装后脚本、钥匙串/浏览器数据库/压缩解压 API 集合、bundle 身份与背景图均为 deep_gt 字节实证；但安装向导的逐字文案、配置描述文件（mobileconfig）下发 URL 与扩展 ID 未在本次 deep_gt 明文中出现，属父事件 Crossrider 与家族行为参考，已如实标注 [同族参考]。
<!-- HARMONYOS_REPRO_END -->
