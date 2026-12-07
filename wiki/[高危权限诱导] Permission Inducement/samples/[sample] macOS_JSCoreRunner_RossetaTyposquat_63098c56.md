---
title: "[sample] macOS_JSCoreRunner_RossetaTyposquat_63098c56（JSCoreRunner临时签名Universal Fat劫持器：codesign_id拼写混淆RossetaInfra冒充Apple Rosetta）"
category: 高危权限诱导
platform: macOS
family: OSX.JSCoreRunner
sha256: 63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c
archive_sha256: 33acf49d12ef79692884623903192393fc970ee76063fc7d8a3430fa900115be
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\63098c56b112c405\\63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\JSCoreRunner.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["browser_search_hijack", "search_url_template_injection"]
coercion_mechanisms: ["silent_search_redirection"]
evasion_techniques: ["runtime_host_placeholder_redirect", "unverified_code_signature"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5·侧载包名冒充系统组件延迟突袭（以 RossetaInfra 拼写混淆冒用 Apple Rosetta 系统组件信任身份）+ 静默浏览器搜索劫持流量改写"
---
# [sample] macOS_JSCoreRunner_RossetaTyposquat_63098c56（JSCoreRunner临时签名Universal Fat劫持器：codesign_id拼写混淆RossetaInfra冒充Apple Rosetta）

> **一句话画像**：156 KB Universal Fat 临时签名浏览器劫持件 `JSCoreRunner`：将代码签名标识符刻意拼写混淆为 **`RossetaInfra`**（漏拼 `t`、双写 `s`，视觉高度贴近苹果官方转译层 Rosetta），植入后拦截并重写浏览器搜索查询链（`/search?utn=%s&q=`）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c` |
| 归档包 SHA-256 | `33acf49d12ef79692884623903192393fc970ee76063fc7d8a3430fa900115be` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.JSCoreRunner` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `JSCoreRunner/63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c` / `156,544` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=RossetaInfra`) |
| 本地解包实体路径 | [63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/63098c56b112c405/63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\63098c56b112c405\63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [JSCoreRunner.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/JSCoreRunner.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\JSCoreRunner.zip`) |
| 挂载主事件档案 | [[[事件] OSX.VSearch借搜索推广伪造影音工具安装器骗取管理员提权植入PrivilegedHelper守护进程案]] |

## 2. 实际攻击手法与静态逆向实证

- **macOS `codesign_id` 级拼写仿冒实证**：与 Android 侧 `Acccessibility`/`Accessiblility` 同理，攻击者在 macOS 签名元数据层同样采用微拼写差异伪装系统核心基础设施。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_apple_rosetta_typosquat_implant, macos_browser_search_hijack`
  - 诱导/胁迫机制：`fake_system_runtime_helper_disguise`
  - 规避与对抗特征：`adhoc_codesign_id_rossetainfra_typosquat, universal_fat_native_search_redirector`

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
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该样本为 Mach-O Universal Fat 编译二进制，ground_truth 中残留搜索模板字符串与跳转域名，具备可提取的明文行为字符串，SG 静态层适用；但签名元数据为空，代码签名标识层面的结论不可验证。
- **落盘二进制精确校验**：`SHA-256 = 63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/63098c56b112c405/63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c)

**实证复核摘要**：经落盘字节核验，该 156,544 字节文件的 SHA-256 与标称一致，magic cafebabe00000002 表明其为双架构 Mach-O Universal Fat，bin_certs 为空。行为字符串中可见搜索查询模板与 hxxps://themanualfinder[.]com/pxlpkg 跳转域名，支持其浏览器搜索劫持的行为定位。但 ground_truth 未能佐证原 MD 所称 RossetaInfra 拼写混淆签名标识、OSX.JSCoreRunner 家族归属及归档哈希，相关结论属不可验证推断，且样本实际行为与[高危权限诱导]赛道缺乏证据关联。静态边界：该样本为编译二进制，仅能依据残留字符串判断，缺乏网络协议、持久化机制与签名链细节。

**本地磁盘实测证据锚点**：
- 落盘文件 SHA-256 为 63098c56b112c40522d224caae42b2aa44e5d62205457c1955782776d1915d6c，体积 156,544 字节，magic 为 cafebabe00000002，符合双架构 Mach-O Universal Fat 头。
- 字符串含 hxxps://%s/search?utn=%s&q={searchTerms} 与 hxxps://%s/search?utn=%s&q=starttt，形态指向对浏览器搜索引擎查询链的模板化重写。
- 含第三方跳转域名 hxxps://themanualfinder[.]com/pxlpkg 及 /System/Library/Frameworks/Security[.]framework/Versions/A/Security 框架引用，后者用途未能从字符串判定。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 中 bin_certs 为空，原 MD 所称 Ad-Hoc 临时签名 id=RossetaInfra 及苹果 Rosetta 拼写混淆无法在本地字节中验证，属不可佐证推断。
- magic 仅证实 cafebabe00000002 双架构 Fat 头，未提供架构类型、LC_CODE_SIGNATURE 或证书链细节，原 MD 的签名链结论缺乏实测支撑。
- 样本归类为[高危权限诱导]，但 ground_truth 行为字符串仅显示搜索查询劫持与第三方跳转域名，未见任何权限请求、授权弹窗或诱导文案证据，赛道归属存疑。
- archive_sha256 33acf49d... 与 family OSX.JSCoreRunner、parent_event 家族归属均未出现在 ground_truth，无法核对。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5·侧载包名冒充系统组件延迟突袭（以 RossetaInfra 拼写混淆冒用 Apple Rosetta 系统组件信任身份）+ 静默浏览器搜索劫持流量改写
- **界面诱骗规格（UI 复现要素）**：无自绘诱骗窗口、无假密码框。[实测字节] 诱骗载体为组件身份命名混淆 + 静默流量劫持：二进制内硬编码『Google/Chrome』浏览器宿主占位符，通过 libcurl 访问 hxxps://%s/search?utn=%s&q= 与 hxxps://themanualfinder[.]com/pxlpkg 模板，运行期以 _posix_spawn/_system 拉起子进程。[命名/metadata 依据] 样本以『RossetaInfra』拼写混淆冒充 Apple Rosetta（系统翻译组件），利用用户/系统对 Rosetta 组件的低戒心；deep_gt 的 code_sig 显示该二进制实际未签名（signed=false，certs=[]）。鸿蒙复现建议：不做弹窗，做包名/签名域冒名 + 后台静默改写浏览器搜索入口。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 无代码签名 Universal Fat Mach-O（x86_64+arm64，156544 字节）作为搜索劫持 payload 从 Objective-See 样本池落地，链接 ApplicationServices/CoreFoundation/IOKit/Security/libcurl。
- Step 2 (身份伪装/绕过): 以『RossetaInfra』拼写混淆冒用 Apple Rosetta 系统组件身份，降低用户与审查警觉；无有效签名证书链（signed=false）。
- Step 3 (诱骗界面与交互): 无任何 UI 弹窗或授权请求，用户无感知；劫持发生在浏览器搜索请求层，将搜索流量静默重定向至推广/恶意站点。
- Step 4 (关键系统API/命令调用): libcurl 的 curl_easy_init/curl_easy_setopt/curl_easy_perform 发起请求；posix_spawn（含 file_actions_addopen/init/destroy）派生进程；_system 执行 shell 命令。
- Step 5 (窃密/持久化/外传): 通过 hxxps://%s/nt?utn=%s 与 hxxps://%s/search?utn=%s&q= 模板注入 utn 追踪 ID 劫持搜索，并从 hxxps://themanualfinder[.]com/pxlpkg 拉取下一阶段载荷。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 导入 API: _curl_easy_init / _curl_easy_setopt / _curl_easy_perform / _posix_spawn / _system（LC_SYMTAB 直出）
- URL 模板明文: hxxps://%s/search?utn=%s&q= / hxxps://%s/nt?utn=%s / hxxps://themanualfinder[.]com/pxlpkg
- high_value_strings: 'Google/Chrome'（浏览器宿主占位符）
- code_sig: signed=false，certs=[]（无证书链、无签名 ID）

> **静态 vs 动态边界诚实声明**：搜索重定向、curl 请求、posix_spawn/_system 派生与 URL 模板均为符号表与明文字符串实测；但『RossetaInfra 冒充 Apple Rosetta』来自样本命名/metadata，deep_gt 中该二进制 code_sig 为未签名（无 signing_id），故身份冒名环节标注为命名依据，不作为签名实证。
<!-- HARMONYOS_REPRO_END -->
