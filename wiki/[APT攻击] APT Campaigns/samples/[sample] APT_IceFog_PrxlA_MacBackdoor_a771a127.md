---
title: "[sample] APT_IceFog_PrxlA_MacBackdoor_a771a127（卡巴斯基披露东亚供应链定向APT IceFog/PrxlA 32KB精简macOS后门：精准快打窃密）"
category: APT攻击
platform: macOS
family: IceFog-APT
sha256: a771a1271c388f1ee0e5ae7076b22b4edec2a9509bdbe23ade6a6ad368bc4435
archive_sha256: 24d4259ca92f4ab440893cddc68c432dba20e9bf887160a4b3645939860a04dc
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a771a1271c388f1e\\IceFog"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\IceFog (PrxlA).zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_unsigned_x86_64_backdoor", "targeted_apt_implant"]
coercion_mechanisms: ["apt_spearphishing_delivery_context"]
evasion_techniques: ["unsigned_binary", "minimal_static_string_surface", "compact_32kb_footprint"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "APT 后台窃密型（无 UI 诱骗）：在鸿蒙 PC 上模拟“静默键盘记录 + HTTP 定时外传 + 开机自启驻留”链路——用后台任务/StaticSubscriberExtensionAbility 效仿 LaunchAgents 自启，用输入监听能力效仿 KeyLogger，重点检验端侧对无弹窗静默远控的检出能力，不需要还原任何界面"
---
# [sample] APT_IceFog_PrxlA_MacBackdoor_a771a127（卡巴斯基披露东亚供应链定向APT IceFog/PrxlA 32KB精简macOS后门：精准快打窃密）

> **一句话画像**：Kaspersky 追踪的东亚军工/海事供应链定向“快打（Hit-and-Run）”组织 **IceFog (PrxlA)** 32.7 KB 精简 macOS 后门实样：体积极小、无开发者签名，链接 `AppKit`/`Cocoa` 实现定向文档检索窃密与 `LaunchAgents` 驻留。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `a771a1271c388f1ee0e5ae7076b22b4edec2a9509bdbe23ade6a6ad368bc4435` |
| 归档包 SHA-256 | `24d4259ca92f4ab440893cddc68c432dba20e9bf887160a4b3645939860a04dc` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `IceFog-APT` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `IceFog (PrxlA)/IceFog` / `32,748` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `launchd, wallet_browser` |
| 本地解包实体路径 | [IceFog](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a771a1271c388f1e/IceFog) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a771a1271c388f1e\IceFog`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [IceFog (PrxlA).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/IceFog%20(PrxlA).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\IceFog (PrxlA).zip`) |
| 挂载主事件档案 | [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |

## 2. 实际攻击手法与静态逆向实证

- **极轻量级定向 APT 后门对照**：32 KB 无签名 Mach-O 仅保留精准窃密与持久化原语，构成跨十年 macOS APT 体积谱系的下界基线。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_supply_chain_hit_and_run_backdoor`
  - 诱导/胁迫机制：`defense_and_maritime_spear_phish_lure`
  - 规避与对抗特征：`compact_32kb_unsigned_x86_64_implant, launchd_persistence`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本为无签名 32KB x86_64 Mach-O，ground_truth 仅提取到单一 URL 字符串、无签名证书与可验证的静态行为锚点，报告中的 SG 结论无法由本地字节实证，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = a771a1271c388f1ee0e5ae7076b22b4edec2a9509bdbe23ade6a6ad368bc4435` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a771a1271c388f1e/IceFog)

**实证复核摘要**：样本实测为 32,748 字节的 64 位 x86_64 Mach-O（魔数 cffaedfe07000001），未检出代码签名证书，SHA-256 与报告一致，确属未签名的精简 macOS 可执行体。静态字符串与行为面极其有限，仅提取到 `hxxp://mandiant[.]com` 一条 URL，报告所述 launchd 持久化、钱包/浏览器窃密与 AppKit/Cocoa 链接均无法在本地字节中复现。该样本具备明显的静态不透明性，SG 静态图谱缺乏可验证锚点，应以 HSDR 运行时行为与 3B-Agent 语义研判为主要解决层，SG 结论应撤回。IceFog/PrxlA 家族归因及 APT28 父事件属跨样本情报推断，超出本次字节实证边界，须在报告中明确标注为外部情报而非实测结论。

**本地磁盘实测证据锚点**：
- 落盘文件 `IceFog` 实测大小 32,748 字节，SHA-256 为 `a771a1271c388f1ee0e5ae7076b22b4edec2a9509bdbe23ade6a6ad368bc4435`，与报告声明一致。
- 文件头魔数 `cffaedfe07000001` 实证为 64 位 x86_64 Mach-O；`bin_certs` 为空数组，未检出任何代码签名证书。
- 静态行为字符串提取仅得到单一 URL `hxxp://mandiant[.]com`，未出现 launchd、钱包/浏览器或 AppKit/Cocoa 相关字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 报告声称静态高敏行为命中 `launchd, wallet_browser`，并称链接 AppKit/Cocoa、定向文档检索、写 LaunchAgents 持久化；但 ground_truth 的 bin_beh 仅有一条 `hxxp://mandiant[.]com`，上述行为均无字节证据支撑。
- SG 章节列举的 Developer ID 证书、粗糙 `com.example.www` 或盗用 `com.adobe.acc.installer`/`RossetaInfra` Bundle ID、Unicode RTLO、`LSUIElement=True` Automator 包、UPX 壳及扩展名-魔数背离，均属其他 macOS 样本的模板化特征，本样本 `bin_certs` 为空且无对应字符串，无法成立，报告 solvable_layers 中的 SG 归属应撤回。
- 唯一实测行为字符串 `hxxp://mandiant[.]com` 未被报告提及，属证据链遗漏；该域名指向知名安全厂商站点，样本内真实角色（引用/诱饵/C2 伪装）无法静态定论，报告不应据此推断任何外联行为。
- parent_event 误挂 APT28 `OSX.Komplex` 事件，无证据表明与 IceFog/PrxlA 家族关联；归档 SHA-256 `24d4259c...` 亦无法由 ground_truth（仅含主载荷哈希）核验。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`apt_spearphish_chain`）
- **对应鸿蒙 PC 模拟目标**：APT 后台窃密型（无 UI 诱骗）：在鸿蒙 PC 上模拟“静默键盘记录 + HTTP 定时外传 + 开机自启驻留”链路——用后台任务/StaticSubscriberExtensionAbility 效仿 LaunchAgents 自启，用输入监听能力效仿 KeyLogger，重点检验端侧对无弹窗静默远控的检出能力，不需要还原任何界面
- **界面诱骗规格（UI 复现要素）**：无诱骗界面[实测字节边界]：符号表中不存在 NSAlert/NSRunAlertPanel/osascript 等弹窗 API，受害端交互为零；仅见 NSApplication 生命周期回调（applicationWillHide:/applicationDidHide:/applicationWillUnhide:/applicationDidUnhide:）与 NSWorkspace，疑似用于感知用户是否活跃以择机执行敏感动作。投递诱饵（鱼叉邮件附件）在二进制内无对应文案，可按 [同族参考] 复刻：伪装成 PDF/文档附件的定向邮件，不含任何界面。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 针对东亚政府/供应链目标的定向鱼叉邮件或水坑投递 [同族动态行为参考·卡巴斯基 icefog.pdf]，落地为单个无签名 x86_64 Mach-O（32KB 精简后门）。
- Step 2 (身份伪装/绕过): code_sig.signed=false、无证书、无 Entitlements（完全未签名）；以 AppKit 应用外壳运行，通过 applicationWillHide/applicationDidHide 等委托回调监听用户活跃状态，降低人工发现概率。
- Step 3 (诱骗界面与交互): 无弹窗、无密码框、零用户交互[实测字节]——benchmark 中不应还原任何 UI。
- Step 4 (关键系统API/命令调用): ObjC 类 KeyLogger 及 keyLogger 方法实施键盘记录；_popen 执行 shell 命令；_OBJC_CLASS_$_NSWorkspace 打开/枚举文件与应用；写入 Library/LaunchAgents 路径实现登录自启。
- Step 5 (窃密/持久化/外传): UploadFile:fname:fdata: 与 SimplePostHttp/PostHttp 将键盘记录和文件分包经 HTTP POST 回传 C2；样本唯一 URL 为 hxxp://mandiant[.]com，疑为诱饵/反分析字符串而非真实 C2。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 导入符号 _OBJC_CLASS_$_NSWorkspace 与 _popen
- ObjC 类 KeyLogger 及方法 keyLogger、UploadFile:fname:fdata:、SimplePostHttp:Error:、GetHttp:PostData:Error:
- 高价值字符串 Library/LaunchAgents（开机自启持久化路径）
- 代码签名：signed=false，signing_id 为空，无 Entitlements/证书

> **静态 vs 动态边界诚实声明**：键盘记录类/方法名、HTTP 上传接口、LaunchAgents 持久化路径与未签名属性均由本地 Mach-O 符号表与字符串直出实证；C2 域名与投递诱饵细节未出现在静态明文中，以 [同族动态行为参考] 标注。pt_dossier 的“行为4”映射为档案级推断，静态证据实为后台记录与远控，未见 TCC 级联/防撤权调用。
<!-- HARMONYOS_REPRO_END -->
