---
title: "[sample] APT_Lazarus_WatchCat_3bb96bfa（朝鲜Lazarus 19KB超轻量macOS加密交易后门WatchCat）"
category: APT攻击
platform: macOS
family: OSX.WatchCat
sha256: 3bb96bfaf492782b38985f4bd6b7e7f9dc22c1332b42bb74b16041298fd31f93
archive_sha256: 2919072fee2918e0a5267a933b1175b7afa303e1ca92f0d27a1c55b33b1db067
first_seen: ObjectiveSee_Archive
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3bb96bfaf492782b\\inner_extracted\\3bb96bfa_WatchCat"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\WatchCat.zip"
attack_surface: ["macos_apt_implant", "native_macho_backdoor"]
coercion_mechanisms: ["fake_crypto_app_lure"]
evasion_techniques: ["launchd_daemon_persistence", "safari_ua_masquerading", "unsigned_or_ad_hoc_binary"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, OSX.WatchCat]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "对应鸿蒙 PC 模拟目标：其他社工投递——用「加密交易」应用作为外壳诱导安装并常驻；启动后注册后台守护任务，模拟 C2 远程命令执行与文件外传。可选权限面：按 pt_dossier（archive_name_match）推断的 ohos.permission.ACCESS_USER_FULL_DISK 增加全盘读取演示，但须标注为同族档案参考，并非本样本静态直出。"
---
# [sample] APT_Lazarus_WatchCat_3bb96bfa（朝鲜Lazarus 19KB超轻量macOS加密交易后门WatchCat）

> **一句话核心结论**：真实 Objective-See `WatchCat.zip` 实测样本（`3bb96bfaf492`，仅 19 KB），朝鲜 Lazarus 针对加密货币从业者的超轻量原生 macOS 后门（Ad-Hoc `watchcat-5555...`），链接 `libcurl.4.dylib` 并借 LaunchAgents 静默驻留拉取指令。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `3bb96bfaf492782b38985f4bd6b7e7f9dc22c1332b42bb74b16041298fd31f93` |
| 归档包 SHA-256 / 体积 | `2919072fee2918e0a5267a933b1175b7afa303e1ca92f0d27a1c55b33b1db067` / `19,273` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **OSX.WatchCat** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）]] |
| 归档内核心路径 | `WatchCat/WatchCat` |
| Mach-O 架构 / 签名链 | `x86_64` / `Ad-Hoc 临时签名` (`id=watchcat-55554944bdc1c0e9500333a1ae7998ec7158fe7d`) |
| 静态命中行为特征 | `launchd_persist` |
| 本地实体归档路径（密码 `infect3d`） | [WatchCat.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3bb96bfaf492782b/inner_extracted/3bb96bfa_WatchCat) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3bb96bfaf492782b\inner_extracted\3bb96bfa_WatchCat`) |

## 2. 实测逆向证据与攻击手法剖析

- **19 KB 极简驻留体**：短小精悍的 x86_64 Mach-O（Ad-Hoc 临时签名），静态检出 `launchd_persist` 与 `libcurl` 外联框架，配合假加密货币看盘应用实施长期定向控制。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验苹果开发者签名链与 `com.apple.*` 同形/伪造标识、TCC/钥匙串/钱包特征、UPX 加壳与脚本诱导串 | **直接命中** |
| `HSDR` | 监测运行期触发 `osascript` 密码框、`dscl` 验密、`TCC.db` 篡改、钥匙串/浏览器凭据读取与 `LaunchAgents` 写入 | **直接命中** |
| `page-tagger` / `3B-Agent` | 结合弹窗属主核验（非系统进程伪造系统偏好设置/更新密码框）与前置假下载/盗版安装向导语境阻断 | 前置协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_trojanized_crypto_app`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_crypto_trading_app_lure`
- **对抗规避手法（`evasion_techniques`）**：`ultra_compact_19kb_macho`, `adhoc_watchcat_codesign`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 该样本是包含明文行为字符串的 66,848 字节 Mach-O，且 bin_certs 为空、内嵌 `com.apple.security.get-task-allow` 权限键；因此 SG 可以直接核验静态签名和权限异常，无需依赖未获证实的伪造密码框特征。
- **落盘二进制精确校验**：`SHA-256 = 3bb96bfaf492782b38985f4bd6b7e7f9dc22c1332b42bb74b16041298fd31f93` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3bb96bfaf492782b/inner_extracted/3bb96bfa_WatchCat)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：实测样本是 66,848 字节的 Mach-O 后门载荷，ground_truth 明确显示 LaunchDaemons 路径写入、`sw_vers -productName` 命令串、Safari 伪装 UA 及 get-task-allow 权限键，支持其作为 Lazarus WatchCat 轻量 macOS 后门的定位。但样本内未检出任何假密码弹窗、网页登录框或 C2 URL，readme.txt 只是公开分析链接；原报告的 19 KB 体积、LaunchAgents 驻留、libcurl 链接与 osascript 密码框等表述超出字节证据，应按实测重写。

**本地磁盘实测证据锚点**：
- 解包核心载荷 `WatchCat/WatchCat` 是 66,848 字节的 Mach-O（SHA-256 `3bb96bfaf492782b38985f4bd6b7e7f9dc22c1332b42bb74b16041298fd31f93`），实测包含 `/Library/LaunchDaemons/%s` 与 `_InsertToLaunchDaemons` 字符串，对应写入 launchd 守护进程来实现持久化。
- 二进制实测包含 Safari UA 串（Mac OS X 10_13_6 / Safari 605.1.15）与 `sw_vers -productName` 命令串，说明具备伪装 HTTP 请求和采集宿主系统版本的能力。
- 二进制包含 `com.apple.security.get-task-allow` 权限键串，且 `bin_certs` 为空（无证书链）；readme.txt 仅含 Objective-See、SentinelOne 与 VirusTotal 的分析参考链接（hxxps://objective-see[.]com/...、hxxps://www[.]sentinelone[.]com/...、hxxps://www[.]virustotal[.]com/...），并非 C2 地址。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称载荷为“仅 19 KB”的超轻量体（归档 19,273 字节），但实测解包载荷 WatchCat/WatchCat 为 66,848 字节，`ultra_compact_19kb_macho` 标签和体积口径与实测不符。
- 原报告称样本“借 LaunchAgents 静默驻留”，但实测字符串为 `/Library/LaunchDaemons/%s` 与 `_InsertToLaunchDaemons`，持久化目标应为 LaunchDaemons。
- 原报告中的 Ad-Hoc 签名标识 `watchcat-55554944...`、链接 `libcurl.4.dylib` 及 C2 拉取指令在 ground_truth 中没有对应证据（bin_certs 为空、urls 为空），属于未经字节核验的推断。
- SG/HSDR 均标注“直接命中”，但原报告所依据的 com.apple.* 伪造、TCC/钥匙串读取、osascript 假密码框与 UPX 加壳在实测字符串中均未出现，因此命中判断超出了证据边界。
- 归档 SHA-256 `2919072...` 未被 ground_truth 覆盖，无法核验；写入磁盘的文件扩展名标为 zip，但 magic 为 cffaedfe（Mach-O），这是因为 E1 指向解包内层后，元数据口径没有同步更新。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`rat_loader_dropper`）
- **对应鸿蒙 PC 模拟目标**：对应鸿蒙 PC 模拟目标：其他社工投递——用「加密交易」应用作为外壳诱导安装并常驻；启动后注册后台守护任务，模拟 C2 远程命令执行与文件外传。可选权限面：按 pt_dossier（archive_name_match）推断的 ohos.permission.ACCESS_USER_FULL_DISK 增加全盘读取演示，但须标注为同族档案参考，并非本样本静态直出。
- **界面诱骗规格（UI 复现要素）**：窗口载体：伪装成加密货币交易 App（[同族参考] WatchCat 家族以假加密交易应用投递；deep_gt 未提供 DMG/PKG/Info.plist，无法静态还原应用包结构）。标题/图标：使用加密货币、行情交易类名称与图标（[同族参考]）。逐字文案：静态未提取到任何 UI 字符串（objc_classes/objc_methods 为空，high_value_strings 仅有 launchctl/LaunchDaemons 路径），本样本没有实测弹窗原文；复现时建议使用中性「实时行情」「登录账户」「开始交易」文案，并明确标注为非实测。按钮：设计「登录/开始交易」按钮，点击后进入无真实功能的行情页以维持进程；不弹假系统密码框、不弹 TCC 权限框（静态无此证据）。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): WatchCat.zip 解包得到 66,848 字节的 x86_64 Mach-O，以「加密交易应用」名义诱导用户手动运行；deep_gt 中 dmg=null、xar_pkg=null，入口为裸二进制或应用包内可执行文件，无 DMG/PKG 安装外壳证据。
- Step 2 (身份伪装/绕过): 二进制采用 ad-hoc 签名（signing_id=watchcat-55554944bdc1c0e9500333a1ae7998ec7158fe7d，adhoc=true，certs=[]），携带 com.apple.security.get-task-allow、temporary-exception.files.absolute-path.read-only、temporary-exception.mach-lookup.global-name 三项 Entitlements；无开发者 ID/公证，降低 Gatekeeper 拦截门槛。
- Step 3 (诱骗界面与交互): 静态无 ObjC 类/方法、无 UI 文案，无法证明存在弹窗；[同族动态行为参考] 以假加密交易界面维持用户信任并让进程常驻；pt_dossier（archive_name_match）另将其映射为行为2/行为4，并标注 TCC_PERM，但本样本未提取到 TCC 提示或假密码框字符串，复现时须标注为档案参考。
- Step 4 (关键系统API/命令调用): 导入 _popen 执行 shell 命令，_curl_easy_init/_curl_easy_setopt/_curl_easy_perform/_curl_easy_cleanup 建立 HTTP C2 与文件上传/下载；高价值字符串 'launchctl load %s > /dev/null 2>&1 &' 与 'Library/LaunchDaemons/%s' 表明写入 LaunchDaemon plist 并加载为开机自启守护进程。
- Step 5 (窃密/持久化/外传): 通过 libcurl 回连 C2（静态 urls=[]，未提取到 URL/域名，推测运行时配置或加密），由 popen 执行远程下发的 shell 命令并外传文件；LaunchDaemon 提供持久化。远程 shell 命令集与文件窃取范围属于家族动态参考，并非静态直出。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 导入符号：_popen、_curl_easy_init、_curl_easy_setopt、_curl_easy_perform、_curl_easy_cleanup（shell 执行 + HTTP C2/文件传输）
- CodeDirectory signing_id=watchcat-55554944bdc1c0e9500333a1ae7998ec7158fe7d，adhoc=true，certs=[]（ad-hoc 签名，无开发者证书）
- Entitlements：com.apple.security.get-task-allow、com.apple.security.temporary-exception.files.absolute-path.read-only、com.apple.security.temporary-exception.mach-lookup.global-name
- 高价值字符串：'launchctl load %s > /dev/null 2>&1 &' 与 'Library/LaunchDaemons/%s'（LaunchDaemon 持久化）

> **静态 vs 动态边界诚实声明**：本地字节直接证实：libcurl/popen 导入、LaunchDaemons 持久化字符串、ad-hoc signing_id 与 Entitlements；未能静态证实：无 ObjC/UI 字符串、无 URL/域名（urls=[]）、无 DMG/PKG/Info.plist；结合 66KB 体积与无 UI 符号，推测该 Mach-O 为假加密交易 App 内的后门载荷，外层界面壳未随 deep_gt 提供。因此假加密交易界面、远程命令集以及 pt_dossier 中的行为2/行为4（TCC_PERM、ACCESS_USER_FULL_DISK 推断）均标注为同族档案参考，复现时不得当作本样本实测字节。
<!-- HARMONYOS_REPRO_END -->
