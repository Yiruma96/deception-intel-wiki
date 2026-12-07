---
title: "[sample] macOS_Dummy_NodePkgCryptoTrojan_ced05b1f（OSX.Dummy 35.4MB Node.js/pkg封装加密社区木马：终端诱跑+代理劫持+钱包凭据窃密）"
category: 密码框诱导
platform: macOS
family: OSX.Dummy
sha256: ced05b1f429ade707691b04f59d7929961661963311b768d438317f4d3d82953
archive_sha256: bab793de85b0c5791884df869903ac2ec40ed00909defcdd0041e9935711fa07
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ced05b1f429ade70\\script"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Dummy.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["unsigned_x86_64_macho", "35mb_binary_bloat_payload"]
coercion_mechanisms: ["unverified_terminal_execution_lure"]
evasion_techniques: ["no_extractable_certificates", "no_plaintext_behavior_strings", "oversized_35mb_payload"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
analyzed_at: 2026-12-07
wave: overnight-wave-21
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框：以 ArkUI CustomDialog 还原「安装加密工具需管理员密码」的脚本式密码索取（隐藏输入、继续/取消按钮），捕获后演示提权动作（HarmonyOS 侧以敏感 ohos.permission.* 申请弹窗类比 macOS sudo）；配套演示常驻自启配置写入、系统代理劫持与钱包/凭据读取外传的沙箱 mock 链路。"
---
# [sample] macOS_Dummy_NodePkgCryptoTrojan_ced05b1f（OSX.Dummy 35.4MB Node.js/pkg封装加密社区木马：终端诱跑+代理劫持+钱包凭据窃密）

> **一句话画像**：Patrick Wardle 披露的 `OSX.Dummy` 实测二进制（`script`，35.4 MB x86_64）：攻击者在加密货币社群冒充管理员诱导 Mac 用户在终端执行脚本绕过 Gatekeeper，投放打包完整 Node.js 运行时的巨型载荷实现钱包凭据窃密、代理篡改与 LaunchDaemon 驻留。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `ced05b1f429ade707691b04f59d7929961661963311b768d438317f4d3d82953` |
| 归档包 SHA-256 | `bab793de85b0c5791884df869903ac2ec40ed00909defcdd0041e9935711fa07` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS` / `OSX.Dummy` |
| 样本来源池 | `ObjectiveSee_Local`（本地长期持久化样本库） |
| 样本内路径 / 体积 | `Dummy/script` / `35,423,119` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| 静态高敏行为命中 | `browser_or_wallet_theft, dns_or_proxy_hijack, launchd_persist` |
| 本地解包实体路径 | [script](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ced05b1f429ade70/script) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ced05b1f429ade70\script`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [Dummy.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Dummy.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Dummy.zip`) |
| 挂载主事件档案 | [[[事件] ModStealer与PokerStealer与Activator跨形态脚本及盗版激活器窃取macOS口令与1Password钥匙串]] |

## 2. 实际攻击手法与静态逆向实证

- **35 MB Node.js 膨胀伪装实证**：内嵌完整 Node.js 模块树（如 `node-inpath`），无开发者签名，命中 `browser_or_wallet_theft`、`dns_or_proxy_hijack`、`launchd_persist`，是当今“终端粘贴运行 + 巨型运行时打包”手法的早期经典原型。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_terminal_curl_pipe_lure, macos_node_pkg_bundled_trojan`
  - 诱导/胁迫机制：`crypto_slack_telegram_admin_script_lure`
  - 规避与对抗特征：`35mb_nodejs_pkg_binary_bloat, launchd_persistence_and_proxy_hijack`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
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
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 本地字节中 bin_beh 与 bin_certs 均为空，35,423,119 字节的 64 位 x86_64 Mach-O 无任何可落地静态规则的明文行为串，故剔除 SG 层。
- **落盘二进制精确校验**：`SHA-256 = ced05b1f429ade707691b04f59d7929961661963311b768d438317f4d3d82953` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ced05b1f429ade70/script)

**实证复核摘要**：本地实体为 35,423,119 字节、magic `cffaedfe` 的无证书 x86_64 Mach-O，哈希与报告一致，但 `bin_beh` 为空，静态提取未获得任何明文行为串，钱包窃密、代理劫持、LaunchDaemon 持久化与内嵌 Node.js 模块树均无法在本地字节层复核。样本位于「密码框诱导」目录，却无假密码框、网页登录框或银行覆盖层等 UI 证据，按现有证据只能界定为无界面后台窃密木马载荷，建议改归 `silent_infostealer_dropper` 子赛道。静态分析边界为不透明二进制，现阶段只能依赖 HSDR 与 3B-Agent 行为层。

**本地磁盘实测证据锚点**：
- 本地实体 `script` 实测 SHA-256 为 `ced05b1f429ade707691b04f59d7929961661963311b768d438317f4d3d82953`，大小 35,423,119 字节，与 MD 完全一致。
- 文件头 magic `cffaedfe07000001` 可确认为 64 位 x86_64 Mach-O；`bin_certs` 为空，未提取到任何签名证书。
- `bin_beh` 为空数组，本地静态提取未获得任何明文行为字符串（无 URL、无路径、无模块名），静态行为边界为不透明二进制。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称的静态高敏命中（browser_or_wallet_theft、dns_or_proxy_hijack、launchd_persist）及内嵌 Node.js 模块树，在 ground_truth 中无任何对应字符串（bin_beh 为空），全部无法复核。
- MD 将 SG 列为可命中层，但本地无明文特征可支撑静态规则，属对不透明二进制的能力高估。
- MD 将样本归入「密码框诱导」，但 ground_truth 无任何假密码框、网页登录框或银行覆盖层证据，赛道定义与样本形态不符。
- MD 标题称 Node.js/pkg 封装，ground_truth 只能确认 64 位 Mach-O 与体积，封装结构与运行时类型未获验证。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框：以 ArkUI CustomDialog 还原「安装加密工具需管理员密码」的脚本式密码索取（隐藏输入、继续/取消按钮），捕获后演示提权动作（HarmonyOS 侧以敏感 ohos.permission.* 申请弹窗类比 macOS sudo）；配套演示常驻自启配置写入、系统代理劫持与钱包/凭据读取外传的沙箱 mock 链路。
- **界面诱骗规格（UI 复现要素）**：窗口载体：原样本为 Terminal 内脚本式提示（静态无 osascript/NSAlert/GUI 工具包证据）；鸿蒙复现改用 ArkUI CustomDialog 模态框 [复现规格]。标题/图标伪装：[同族参考] 标题如「安装 Crypto 工具需要管理员权限」，图标借用 Terminal 或加密货币应用图标。逐字诱骗文案：[同族参考] 英文「Please enter your password to continue the installation」，中文「请输入管理员密码以完成安装」，密码输入隐藏回显；按钮「继续/安装」与「取消」。注意：[实测字节] 无 —— 诱骗原文封在 35MB pkg 二进制内不可读，全部 UI 文案为同族动态推导，Benchmark 中需标注为同族参考。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): [同族动态行为参考+MD记录] 在 Discord/加密货币社群以「免费加密货币工具/赠品」名义分发，诱导用户把安装命令粘贴进 Terminal 执行或直接运行下载的应用；MD 记录 coercion=unverified_terminal_execution_lure，样本本体为无签名 x86_64 Mach-O（arch 等静态实证）。
- Step 2 (身份伪装/绕过): [静态实证] 现有分析记录标注无可用证书（no_extractable_certificates）、无明文行为字符串；35,423,119 字节单文件为 zeit/pkg 封装的 Node.js 程序，借正常 Node 应用的体积与运行时掩盖恶意 JS 载荷、规避符号/strings 审计；未签名应用首跑需诱导用户经 Gatekeeper「右键-打开/仍要打开」放行。
- Step 3 (诱骗界面与交互): [同族动态行为参考] 脚本以安装欢迎语铺垫后，在终端输出「Please enter your password…」索取管理员密码（脚本式假密码框），使用户误以为安装必需；因 pkg 内 JS 无明文，提示原文静态不可还原。
- Step 4 (关键系统API/命令调用): [同族参考] 捕获密码后经 sudo -S 提权，写入 /Library/LaunchDaemons/*.plist 实现开机常驻，并拉起内嵌 Node.js 载荷（静态仅证实 Node 运行时：DLOpen、V8 Isolate 等符号，JS 层调用不可见）。
- Step 5 (窃密/持久化/外传): [MD 记录+同族参考] 载荷执行系统代理设置劫持与浏览器/钱包凭据读取并外传（标题记录「代理劫持+钱包凭据窃密」）；OSX.Dummy 变体另会下载第二阶段脚本及挖矿组件。外传域名静态不可见（无明文 URL），复现时用沙箱 mock 接收端。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- deep_gt.macho：arch=x86_64、ncmds=16、LC_SYMTAB 符号数 243,692、frameworks 仅 [CoreFoundation]、runtimes 为空。
- api_symbols 含 '/Users/zeit/pkg-fetch/precompile/node/out/Release/libicui18n.a(coptccal.o)' 与 '__ZN4nodeL6DLOpenERKN2v820FunctionCallbackInfoINS0_5ValueEEE'——证实为 zeit/pkg 封装的 Node.js 单文件运行时（size=35,423,119）。
- 符号表主体为 '__ZN2v88internal*'（V8 HeapExplorer/MacroAssembler）、'__ZN6icu_60*'（ICU i18n）、'__ZN6disasm15DisassemblerX645SetCCEPh' 等运行库符号，无 ObjC 类/方法名与安全框架导入，佐证业务逻辑以 JS 封装在 pkg 内。

> **静态 vs 动态边界诚实声明**：本地字节/符号表直接证实：x86_64 pkg 壳、243,692 条 Node/V8/ICU 符号、35.4MB 体积，以及 MD 静态结论中的无可用证书与无明文行为字符串。但终端诱骗原文、密码索取提示及代理劫持/钱包窃密的 JS 逻辑全部封在 pkg 二进制内（编译期封装、无明文），无法纯静态还原，相应交互链均已按 OSX.Dummy 家族动态行为以 [同族动态行为参考] 标注，未冒充静态字节直出。
<!-- HARMONYOS_REPRO_END -->
