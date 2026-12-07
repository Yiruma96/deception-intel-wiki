---
title: "[sample] macOS_MacDefender_FakeAVScareware_feb61676（OSX.MacDefender/MacSecurity经典假杀毒恐吓软体：LSUIElement隐身+弹色情页恐吓套取信用卡）"
category: 密码框诱导
platform: macOS
family: OSX.MacDefender
sha256: feb61676d645b4a419f0e80d5313911e58362332a2f787937b8ff80300053992
archive_sha256: 44efe0a8da89ddd59653e40fec6694cbc3eb6e24489f470ef8121059879c22d6
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\feb61676d645b4a4\\MacSecurity"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\MacDefender (MacProtector, MacSecurity).zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_fake_av_scareware", "adult_site_browser_hijack"]
coercion_mechanisms: ["porn_site_infection_scare", "fake_antivirus_infection_warning"]
evasion_techniques: ["unsigned_universal_fat_binary"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码/凭证框：先复现假杀毒扫描结果窗口，再弹出仿系统密码/凭证弹窗，要求输入密码或凭证以清除威胁，并配合色情站点恐吓页制造感染恐慌"
---
# [sample] macOS_MacDefender_FakeAVScareware_feb61676（OSX.MacDefender/MacSecurity经典假杀毒恐吓软体：LSUIElement隐身+弹色情页恐吓套取信用卡）

> **一句话画像**：迫使苹果紧急更新 XProtect 的里程碑式 macOS 假杀毒恐吓样本 `MacDefender / MacSecurity.app`（`com.alppe.it`，`LSUIElement=True`，311 KB）：安装后故意在浏览器自动弹出色情网站制造“已中毒”恐慌，随即诱导用户在假杀毒注册页填入信用卡号与安全码。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `feb61676d645b4a419f0e80d5313911e58362332a2f787937b8ff80300053992` |
| 归档包 SHA-256 | `44efe0a8da89ddd59653e40fec6694cbc3eb6e24489f470ef8121059879c22d6` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `OSX.MacDefender` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `MacDefender (MacProtector, MacSecurity)/MacSecurity.app/Contents/MacOS/MacSecurity` / `311,588` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `无签名` (`id=N/A`) |
| Bundle ID / 名称 / 隐身标记 | `com.alppe.it` / `MacSecurity` / `LSUIElement=True` |
| 静态高敏行为命中 | `wallet_browser` |
| 本地解包实体路径 | [MacSecurity](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/feb61676d645b4a4/MacSecurity) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\feb61676d645b4a4\MacSecurity`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [MacDefender (MacProtector, MacSecurity).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/MacDefender%20(MacProtector,%20MacSecurity).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\MacDefender (MacProtector, MacSecurity).zip`) |
| 挂载主事件档案 | [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |

## 2. 实际攻击手法与静态逆向实证

- **人为制造恐慌场景 + 假注册绑卡实证**：二进制内置多条用于故意触发恐慌的成人域列表与隐藏 Dock 标识（`LSUIElement=True`），与当今全屏假 Apple Support 弹窗诈骗一脉相承。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_antivirus_credit_card_phish, macos_scareware_browser_hijack`
  - 诱导/胁迫机制：`auto_opened_adult_sites_virus_infection_scare, fake_av_registration_credit_card_form`
  - 规避与对抗特征：`lsuielement_true_hidden_app_bundle, seo_poisoning_auto_download_pkg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `3B-Agent` + `SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 载荷为未加密的 Mach-O Universal Fat，二进制内保留成人站点、mac-defence[.]com 及模板化回连 URL 等明文特征，静态层可直接覆盖，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = feb61676d645b4a419f0e80d5313911e58362332a2f787937b8ff80300053992` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/feb61676d645b4a4/MacSecurity)

**实证复核摘要**：本地字节核验确认该样本为未签名的 Mach-O Universal Fat 恐吓程序，明文成人站点链接与 mac-defence[.]com 回连/推广 URL 支撑“弹色情页制造中毒恐慌”的行为画像。ground_truth 未提供 Info.plist 字段或信用卡表单证据，LSUIElement、Bundle ID、wallet_browser 命中及“信用卡号/安全码”细节均无法由现有字节事实闭环，须按实测证据重写并降低相关表述置信度。样本静态可解，不属于不透明二进制。

**本地磁盘实测证据锚点**：
- 磁盘实体 MacSecurity 实测 311,588 字节，SHA-256 与报告一致（feb61676…053992），magic 为 cafebabe（Mach-O Universal Fat），bin_certs 为空即无内嵌签名。
- 二进制明文含 hxxp://gay[.]porn[.]com、hxxp://www[.]porn[.]com 等成人站点与 hxxp://mac-defence[.]com，印证以成人内容制造“中毒”恐慌并导流的恐吓逻辑。
- 含 hxxp://%@/mac[.]php%@、hxxp://%@/i[.]php%@、hxxp://%@ 等模板化 URL，提示按活动/推广参数回连的服务端编排。

**自查纠偏记录（较旧版报告修正项）**：
- 报告中的 Bundle ID `com.alppe.it` 与 `LSUIElement=True` 在 ground_truth 中无 Info.plist 事实支撑，无法核验。
- “假杀毒注册页收集信用卡号与安全码”及静态命中 `wallet_browser` 在 ground_truth 字符串中无直接对应，仅有 mac-defence[.]com 的购买/回连 URL。
- “迫使苹果紧急更新 XProtect”属外部历史叙事，非本地字节事实。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码/凭证框：先复现假杀毒扫描结果窗口，再弹出仿系统密码/凭证弹窗，要求输入密码或凭证以清除威胁，并配合色情站点恐吓页制造感染恐慌
- **界面诱骗规格（UI 复现要素）**：窗口载体：AppKit 原生 NSAlert 与主窗口（类 MainWnd/Scanner）。[实测字节] NSAlert/NSWorkspace 类引用、LSSharedFileList 登录项 API、恐吓/色情域名 hxxp://mac-defence[.]com、hxxp://www[.]porn[.]com、hxxp://buy-viagra-now[.]net、未签名 x86_64/i386。[档案匹配] pt_dossier（archive_name_match）标记 LSUIElement 隐身与 PWD_DIALOG 假密码框信号。[同族参考] 经典 MacDefender 动态交互：打开伪装成 'Mac Defender 安全扫描器' 的窗口，列出 '发现 N 个病毒/威胁'，按钮为 Remove/Register/Continue；点 Remove 后经 NSWorkspace 打开 mac-defence[.]com 的 i.php/mac.php 支付页，表单要求填写姓名、信用卡号、有效期、CVV；同时自动弹出色情网页制造 '已感染' 恐慌；逐字弹窗文案因 high_value_strings 为空，无法仅凭静态分析直接提取。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 未签名 x86_64/i386 通用 Mach-O（本地样本名 MacSecurity，311KB 裸二进制），以 MacDefender/MacProtector/MacSecurity 假杀毒软件形态启动；[档案匹配] pt_dossier 标记 LSUIElement 后台隐身。
- Step 2 (身份伪装/绕过): code_sig.signed=false 无签名；类与方法命名为 MainWnd/Scanner，scanSystemNotifyFromControlCenter、cleanupSystem 伪装系统扫描与清理；经 LSSharedFileList 写入登录项实现开机自启。
- Step 3 (诱骗界面与交互): NSAlert 弹假杀毒告警，NSWorkspace 打开色情/恐吓站点（hxxp://www[.]porn[.]com、hxxp://buy-viagra-now[.]net 等实测 URL）制造 '已感染' 恐慌；[同族参考] Remove/Register 按钮导向 mac-defence[.]com 支付页要求信用卡。
- Step 4 (关键系统API/命令调用): NSAlert/NSWorkspace；WebKit 加载 hxxp://%@/i[.]php%@、hxxp://%@/mac[.]php%@ 远程页面；LSSharedFileListInsertItemURL / kLSSharedFileListSessionLoginItems 持久化。
- Step 5 (窃密/持久化/外传): 远程支付表单收集信用卡姓名/卡号/CVV 回传；登录项持久化；[同族参考] 后续变种持续弹窗并升级收费。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- `_OBJC_CLASS_$_NSAlert` 与 `_OBJC_CLASS_$_NSWorkspace`（原生弹窗与打开外部 URL 能力）
- `_LSSharedFileListInsertItemURL` / `_kLSSharedFileListSessionLoginItems`（登录项持久化）
- ObjC 方法 `-[MainWnd scanSystemNotifyFromControlCenter]`、`-[MainWnd cleanupSystem]`、`-[Scanner SystemCleanedup]`（伪装系统扫描/清理）
- URL 列表含 `hxxp://mac-defence[.]com`、`hxxp://www[.]porn[.]com`、`hxxp://buy-viagra-now[.]net`，且 code_sig.signed=false 无签名

> **静态 vs 动态边界诚实声明**：NSAlert/NSWorkspace、登录项 API、色情/恐吓域名与无签名为字节实证；假杀毒弹窗逐字文案未出现在静态明文（high_value_strings 为空），支付/恐吓页面为远程 i.php/mac.php 动态内容，LSUIElement 与 1A 判定来自 pt_dossier 的 archive_name_match，故以 [档案匹配]/[同族参考] 标注。
<!-- HARMONYOS_REPRO_END -->
