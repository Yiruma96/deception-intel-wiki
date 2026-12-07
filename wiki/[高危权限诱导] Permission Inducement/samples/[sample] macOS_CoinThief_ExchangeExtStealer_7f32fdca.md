---
title: "[sample] macOS_CoinThief_ExchangeExtStealer_7f32fdca（OSX.CoinThief比特币窃密木马：注入恶意浏览器扩展劫持交易所登录表单与钱包）"
category: 密码框诱导
platform: macOS
family: CoinThief
sha256: 7f32fdcaefee42f93590f9490ab735ac9dfeb22a951ff06d721145baf563d53b
archive_sha256: 01dcad8ac313a9c19f417ef4256ffad42bd4750d66df70fab207ab191611e5ef
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7f32fdcaefee42f9\\CoinThief"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\CoinThief.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_userland_macho", "browser_extension_injection"]
coercion_mechanisms: ["trojanized_piracy_tool_lure"]
evasion_techniques: ["unsigned_binary", "silent_background_credential_harvest"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为2B·过权索取全盘访问"
harmony_demo_mapping: "黑 2B：鸿蒙 PC 模拟伪装比特币行情工具/盗版软件投递，安装后向浏览器扩展目录写入载荷并索取 ohos.permission.ACCESS_USER_FULL_DISK，劫持交易所登录表单与钱包页面"
---
# [sample] macOS_CoinThief_ExchangeExtStealer_7f32fdca（OSX.CoinThief比特币窃密木马：注入恶意浏览器扩展劫持交易所登录表单与钱包）

> **一句话画像**：macOS 首款专门针对加密货币用户的经典窃密木马 `OSX.CoinThief`（x86_64，66.5 KB）：借盗版/破解工具诱骗运行后，向 Safari/Chrome 植入恶意浏览器扩展劫持 Mt.Gox/BTC-e 等交易所网页登录凭据与本地钱包数据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `7f32fdcaefee42f93590f9490ab735ac9dfeb22a951ff06d721145baf563d53b` |
| 归档包 SHA-256 | `01dcad8ac313a9c19f417ef4256ffad42bd4750d66df70fab207ab191611e5ef` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `CoinThief` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `CoinThief/CoinThief` / `66,508` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `browser_or_wallet_theft` |
| 本地解包实体路径 | [CoinThief](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7f32fdcaefee42f9/CoinThief) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7f32fdcaefee42f9\CoinThief`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [CoinThief.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/CoinThief.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CoinThief.zip`) |
| 挂载主事件档案 | [[[事件] Firefox与App Store曝数十款高仿Rabby OKX与假加密钱包扩展窃取助记词]] |

## 2. 实际攻击手法与静态逆向实证

- **扩展注入型凭据劫持实证**：Mach-O 无有效开发者签名，命中 `browser_or_wallet_theft` 目标路径，印证“本地二进制注入浏览器扩展 -> 拦截合法网站密码框”无需伪造钓鱼域名即可窃密。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_browser_extension_injection, crypto_exchange_credential_hijack`
  - 诱导/胁迫机制：`trojanized_mac_utility_lure`
  - 规避与对抗特征：`safari_chrome_extension_form_grabbing, silent_background_credential_theft`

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
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 本次实测中 bin_beh 为空，该二进制未提取到任何明文行为字符串，SG 静态行为层此前的结论在字节层面没有依据，因此剔除 SG，仅保留基于元数据与投递链的 HSDR、3B-Agent 层。
- **落盘二进制精确校验**：`SHA-256 = 7f32fdcaefee42f93590f9490ab735ac9dfeb22a951ff06d721145baf563d53b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7f32fdcaefee42f9/CoinThief)

**实证复核摘要**：根据本地实测，只能确认该样本是一个 66,508 字节、没有签名证书的 Mach-O 64 位 x86_64 载荷，其哈希与体积均与 MD 记载相符。原 MD 所述的 Safari/Chrome 扩展注入、交易所登录表单劫持与本地钱包窃取等行为，在 ground_truth 中找不到任何 bin_beh 字符串可供复核，这些结论属于对不透明编译二进制的行为外推。按照该样本“向合法交易所页面植入扩展、静默抓取凭据，且没有假密码弹窗、网页钓鱼框或银行覆盖层”的特征，应将其从“密码框诱导”主赛道改判为静默窃密子赛道，静态分析深度只能达到 opaque_binary_behavior_only。

**本地磁盘实测证据锚点**：
- 本地确实存在实体文件 CoinThief，实测体积为 66,508 字节，实际 SHA-256 `7f32fdcaefee42f93590f9490ab735ac9dfeb22a951ff06d721145baf563d53b` 与 MD 记载的主载荷哈希完全一致。
- 实测文件头 magic `cffaedfe07000001`，确认为 Mach-O 64 位 x86_64 可执行文件，与 MD 中平台和架构的描述吻合。
- 本地实测中 `bin_certs` 与 `bin_beh` 均为空：未提取到代码签名证书，也未提取到任何明文行为字符串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称“静态高敏行为命中 browser_or_wallet_theft”，但在本地实测中 bin_beh 为空数组，没有任何明文行为字符串可以支撑这一命中。
- MD 把 SG 列入 solvable_layers，但在二进制不透明、且没有明文行为字符串的前提下，这一层的结论既不可复核，也无法支撑。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2B·过权索取全盘访问`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑 2B：鸿蒙 PC 模拟伪装比特币行情工具/盗版软件投递，安装后向浏览器扩展目录写入载荷并索取 ohos.permission.ACCESS_USER_FULL_DISK，劫持交易所登录表单与钱包页面
- **界面诱骗规格（UI 复现要素）**：窗口载体：比特币行情/工具类 App 或盗版软件安装包（CoinThief 家族 [同族参考]）；标题/图标：仿行情工具/钱包风格图标；诱骗交互：以正常行情界面掩盖后台扩展安装，无静态弹窗文案证据（high_value_strings 为空）；可能伴随一次管理员授权用于写入浏览器扩展目录（[同族参考]）；按钮：常规「安装/打开」

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以 archive_name_match「CoinThief.zip」形式伪装比特币行情工具/盗版软件分发（Objective-See 语料）
- Step 2 (身份伪装/绕过): deep_gt 证实 signed=false、无证书无 Entitlements，依赖用户已关闭 Gatekeeper 或从非 App Store 渠道运行未签名二进制
- Step 3 (诱骗界面与交互): 展示看似正常的行情/工具界面，后台无感知写入浏览器扩展（静态无任何弹窗字符串佐证）
- Step 4 (关键系统API/命令调用): ObjC 实测引用 NSTask 派生子进程，并用 moveItemAtPath:toPath:error: / removeItemAtPath:error: / createDirectoryAtPath:withIntermediateDirectories:attributes:error: 将恶意扩展文件搬入 Safari/Chrome 扩展目录，JSON 清单读写（dataWithJSONObject:options:error:）；dossier 标注 TCC_PERM 信号，推断索取全盘访问
- Step 5 (窃密/持久化/外传): 扩展劫持交易所登录表单、钱包页面与搜索并窃取凭据外传（币址/账号类）；外传端点未在静态提取到，标注为家族动态参考

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig: signed=false、adhoc=false、无 signing_id/证书/Entitlements
- ObjC 方法实测：moveItemAtPath:toPath:error: / removeItemAtPath:error: / createDirectoryAtPath:withIntermediateDirectories:attributes:error:（文件搬迁安装行为）
- 类引用实测：_OBJC_CLASS_$_NSTask（派生外部进程/安装器）
- JSON 读写实测：dataWithJSONObject:options:error: / JSONObjectWithData:options:error: / contentsOfDirectoryAtPath:error:

> **静态 vs 动态边界诚实声明**：NSTask 与文件搬迁/JSON 读写方法名为本地字节实测；浏览器扩展注入的具体文件、交易所凭据窃取与数据外传端点无静态字符串支撑，按 CoinThief 家族写目（thesafemac）标注为动态参考。
<!-- HARMONYOS_REPRO_END -->
