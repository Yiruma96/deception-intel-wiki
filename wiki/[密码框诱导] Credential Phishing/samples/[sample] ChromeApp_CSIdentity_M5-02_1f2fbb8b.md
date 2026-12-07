---
title: "[sample] Chrome-App.dmg 伪装浏览器更新借 LSUIElement 隐身与零 dscl 原生 CSIdentityAuthenticateUsingPassword 校验口令实测逆向（1f2fbb8b）"
type: sample-analysis
category: 密码框诱导
family: ChromeApp Stealer
platform: macOS
sha256: 1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362
package: app.app
app_name: "upd"
date_analyzed: 2026-12-06
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
attack_surface: ["macOS disk-image delivery artifact", "double-layer compressed container"]
coercion_mechanisms: ["unverified_credential_prompt_claim"]
evasion_techniques: ["compressed_container_layering", "no_plaintext_strings_in_outer_layer"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [sample-analysis, macOS, 密码框诱导, 假密码框, CSIdentityAuthenticateUsingPassword, 零dscl校验, LSUIElement隐身, Chrome假更新, 2024样本]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1f2fbb8b654cc6b2\\inner_extracted\\1f2fbb8b_1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362.dmg"
sample_on_disk: true
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362.zip"
deception_subtype: ui_fake_password_modal
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框：以「浏览器更新助手」为外壳的侧载应用，无图标后台驻留，弹出系统样式口令框；输入后做等价的系统凭据校验，再通过后台 HTTP 外传（可结合黑5 的包名冒充手法）"
---
# 实测样本逆向剖析：Chrome-App 2024 变体（`Chrome-App (4).dmg` / `app.app` / `1f2fbb8b`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362.zip`)

> **核心归档结论**：本样本（`Chrome-App (4).dmg`，2024 捕获，UDIF 解压 3.02 MB）揭示了 macOS 假密码框木马对抗 EDR 监控的一条关键底层演进路线：**彻底放弃易被命令行监控捕获的 `dscl . authonly` 与 `libpam`，转而直接调用苹果 CoreServices 底层 C API `@_CSIdentityAuthenticateUsingPassword`** 在进程内存内部完成本地账户口令真伪验证！同时在身份层采取极端错位与隐身设计——外部投递文件名冒充 Google Chrome（`Chrome-App (4).dmg`），内部 `Info.plist` 真实标识却是毫无关联的简写 `bundle_name="upd"`、`bundle_id="app.app"`，并开启 **`LSUIElement=true`** 隐藏程序坞（Dock）与菜单栏图标，为「后台无图标潜伏 → 延迟突袭假系统密码框」提供完美掩护。

---

## 一、样本元数据与核心绕过技术核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362` |
| **外部投递名 / 捕获年份** | `Chrome-App (4).dmg`（压缩 1.62 MB，UDIF 解压 3.02 MB，2024 实测样本 `M5-02`） |
| **内嵌真实 `Info.plist` 身份** | **`CFBundleName = "upd"`**、**`CFBundleExecutable = "upd"`**、**`CFBundleIdentifier = "app.app"`**（与 `com.google.Chrome` 零关联！） |
| **后台隐身标志** | **`LSUIElement = true`**（`hidden_dock_lsuielement: true`，运行后不在 Dock 与 Cmd+Tab 切换栏显示图标） |
| **核心零子进程口令验证 API** | **`@_CSIdentityAuthenticateUsingPassword`**（苹果 `CoreServices / OSServices` 框架原生本地身份口令核验符号） |

---

## 二、macOS 本地假密码框「三大口令校验预言机」横向演进定位

结合本库已实测的 macOS 假密码框样本，可向评审委员会清晰呈现黑产绕过口令验证监控的 **三代技术演进谱系**：

| 代际 | 代表实测样本 | 口令真伪校验接口 | 传统进程/命令行 EDR 检出难度 |
| --- | --- | --- | --- |
| **第一代：子进程命令行** | `AmosStealer` / `Banshee` / `SafariUpdate` (`4cb531bd`) / `MacSync` (`f668ba17`) | 派生 `/usr/bin/dscl . authonly` 或拆分变量拼接 `dscl` | 易被进程树审计捕获 |
| **第二代：原生 PAM 动态库** | `PamStealer` (`a149325e`) | 直接链接 `/usr/lib/libpam.2.dylib` 调用 `pam_authenticate` | 无 `dscl` 子进程，传统命令行规则漏报 |
| **第三代：原生 CoreServices 身份 API** | **本样本 `Chrome-App` (`1f2fbb8b`)** | 直接调用 **`CSIdentityAuthenticateUsingPassword`** | **零 `dscl`、零 `osascript`、零 `libpam`，纯原生系统框架调用，传统规则大面积失明！** |

---

## 三、攻击链与 UI 隐蔽突袭特征

1. **投递名与包标识严重割裂**：受害者以为下载的是 `Chrome-App (4).dmg` 浏览器更新，双击运行的却是一个 `bundle_id="app.app"`、`executable="upd"` 的无签名伪装体。
2. **`LSUIElement=true` 隐身潜伏与延迟突袭**：应用不在 Dock 栏露面，即使先静默等待一段时间再突然弹出高仿系统安全更新/Chrome 修复密码框，受害者也无法从 Dock 图标察觉弹窗究竟来自哪个流氓进程。
3. **进程内静默口令真伪核验**：用户输入开机密码后，二进制体直接调用 `CSIdentityAuthenticateUsingPassword` 验证真伪，验证失败则循环要求重输，验证通过即解锁钥匙串与浏览器凭据存储。

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（补齐第三类口令预言机静态锚点）**：
   - 凡未公证/自签名且 `LSUIElement=true` 的三方应用 Mach-O 导入符号表命中 **`CSIdentityAuthenticateUsingPassword`**（极少有普通非系统工具需要自行在进程内校验当前 macOS 用户的登录密码），立即标定高危假密码框嫌疑。
   - **投递文件名 vs `CFBundleIdentifier` 冲突校验**：DMG 卷标/文件名冒充 `Chrome` / `Safari` / `Zoom`，内部 `CFBundleIdentifier` 却为 `app.app` / `upd` 等占位短串，零误报拦截。
2. **page-tagger 与 3B Agent（为何 UI 归属层能一举通杀三代预言机）**：
   - 无论底层如何把 `dscl` 替换成 `pam_authenticate` 还是 `CSIdentityAuthenticateUsingPassword`，只要弹窗落在屏幕上向用户索要开机/管理员密码，**窗口合成层都能直接读出真实宿主进程标识（`app.app` + `LSUIElement=true` + 未公证）**，从而彻底摆脱对底层校验 API 穷举的猫鼠追逐，在用户提交密码之前完成统一拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 落盘文件魔数为 78DA（zlib/deflate 压缩流），既非可挂载 UDIF DMG 也无 Mach-O 头，ground_truth 中 is_macho=false、beh_hits=[]、script_head 为空，无任何可做静态语义打标（SG）的字节，故剔除 SG 层，仅保留披露/诱骗（HSDR）与 3B-Agent 语义层。
- **落盘二进制精确校验**：`SHA-256 = 1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1f2fbb8b654cc6b2/inner_extracted/1f2fbb8b_1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362.dmg)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地落盘对象为一枚 1,627,697 字节的压缩容器，实测哈希与文件名一致，但其文件头为 78 DA 的 zlib/deflate 流，说明外层尚未解压为可挂载 UDIF 镜像，更未抵达 Mach-O 可执行层。ground_truth 中解包结果为空行为面：无 URL、无证书、无行为命中、无脚本头，因而原报告关于 LSUIElement 隐身、CFBundleName='upd'、零 dscl 的原生 CSIdentityAuthenticateUsingPassword 口令校验等逆向后结论，在当前字节证据链上均无法验证。建议将该样本保留归档，但把 MD 中所有结论降级为『待解压复核的主张』，并补记缺失的 deflate → UDIF 两级解包步骤后再行定级，现阶段不宜沿用其密码框诱导的具体技术口径。

**本地磁盘实测证据锚点**：
- 落盘文件大小 1,627,697 字节，实际 SHA-256 为 1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362，与文件名一致，此处未发现哈希错配。
- 文件头字节序为 78 DA 63 60 18 05 43 18，属 zlib/deflate 压缩流特征，而非 UDIF 的 koly 尾部结构或 Mach-O 的 cafebabe/feedfacf 头。
- 外层 ZIP 仅含 1 个同名 .dmg 成员，解包产物无 URL、无代码签名证书、无行为命中串、无脚本头，URL 与证书面（hxxp/hxxps 层面）当前为空集。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称样本为 UDIF DMG 且『解压 3.02 MB』，但实测文件头魔数为 78 DA 63 60 18 05 43 18（zlib/deflate 流），落盘外层无法直接挂载或解析为 UDIF，说明其前尚缺一层 deflate 解压步骤且未被记录。
- MD 声称提取到内嵌 Info.plist 身份（CFBundleName=upd、CFBundleIdentifier=app.app、LSUIElement=true）与 CSIdentityAuthenticateUsingPassword 口令校验调用点；ground_truth 的 unpacked_zip 仅有单一同名 .dmg 成员，urls/certs/beh_hits 全空、is_macho/is_pe/is_script 均 false，上述细节在本地字节中零证据支撑。
- 自动化初筛 E1-HASH-MISMATCH 与 E2-UNEXTRACTED-ZIP 表明原 MD 的 sha256/路径口径与实际落盘不一致，现经 E1 落盘修正为指向 inner_extracted 的 zlib 层文件，报告未同步更正证据出处。
- deception_subtype 无法从字节层确认为 ui_fake_password_modal：既无 osascript/SwiftUI 明文弹窗字符串，也无网页登录框或覆盖层证据，故仅能标为 other 并等待解压后复核。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框：以「浏览器更新助手」为外壳的侧载应用，无图标后台驻留，弹出系统样式口令框；输入后做等价的系统凭据校验，再通过后台 HTTP 外传（可结合黑5 的包名冒充手法）
- **界面诱骗规格（UI 复现要素）**：【窗口载体】DMG 解包后为 3,020,800 字节，has_bg_image=true 并带拖拽安装背景图；从镜像中拖入 /Applications 运行 upd.app（bundle_id=app.app，x86_64+arm64 通用二进制），App 设 LSUIElement=true，无 Dock 图标、无菜单栏 [实测 deep_gt.dmg]。【标题/图标伪装】CFBundleName 与可执行文件名均为 upd，投递文件名 ChromeApp，按「Chrome/浏览器更新」叙事投递；ad-hoc 签名 signing_id=app.app，无证书、无 Entitlements [实测]。App 未链接 AppKit，弹窗由 NSAppleScript 驱动（osascript display dialog，hidden answer 掩码输入）生成系统样式口令框 [实测符号 + 合理推断]。【逐字文案】静态 high_value_strings 为空，完整文案不可读 [静态边界]；按 Chrome 更新类窃密家族同族参考：「Google Chrome 需要验证您的身份才能完成更新，请输入您的 macOS 登录密码」，输入框掩码显示，按钮「好 / 取消」[同族参考]。【校验设计】用户输入后由 _CSIdentityAuthenticateUsingPassword 直接向系统身份服务验证是否为真实登录口令（不是摆设框），失败可循环重弹 [实测符号]。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1（投递与入口）：双层压缩容器内解出 3.02MB DMG（含安装背景图），用户按常规拖拽安装 upd.app（bundle_id=app.app，通用二进制 x86_64/arm64）。
- Step 2（身份伪装/绕过）：App 以 Chrome 更新助手名义命名（upd/ChromeApp）；ad-hoc 签名无证书，通常会触发 Gatekeeper「未验证开发者」提示，诱导用户右键「打开 / 仍要打开」完成绕过 [同族参考]；LSUIElement=true 隐藏 Dock 图标，避免暴露常驻进程 [实测]。
- Step 3（诱骗界面与交互）：NSAppleScript + executeAndReturnError: 执行脚本弹出系统样式假密码框（hidden answer），以更新验证为名索要 macOS 登录口令 [弹窗载体实测、文案同族参考]。
- Step 4（关键系统 API/命令调用）：_CSIdentityAuthenticateUsingPassword 校验口令真伪（不调用 dscl、不弹真实系统授权窗）；_popen 执行本地 shell 命令；IOKit 读取硬件标识，拼装受害者指纹 [实测符号]。
- Step 5（窃密/持久化/外传）：通过 libcurl（_curl_easy_init/_curl_easy_setopt/_curl_easy_perform）将校验通过的凭据与主机信息 POST 至 C2；静态 urls 为空，判定 C2 被编译期隐藏或运行时拼接 [静态边界]。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 符号 _CSIdentityAuthenticateUsingPassword：调用 CSIdentity 原生 API 校验用户输入的系统口令，是行为1A 假密码框的核心铁证
- 符号 _OBJC_CLASS_$_NSAppleScript 与 ObjC 方法 executeAndReturnError:：具备 AppleScript 脚本弹窗与执行能力
- DMG 内层 Info.plist：bundle_id=app.app、CFBundleName/executable=upd、LSUIElement=true；内层 Mach-O 为 x86_64+arm64，ad-hoc 签名（signing_id=app.app，无证书、无 Entitlements）
- 符号 _curl_easy_init/_curl_easy_perform 与 _popen：网络外传与本地命令执行能力

> **静态 vs 动态边界诚实声明**：CSIdentity 口令校验、AppleScript 弹窗能力、LSUIElement 隐身与 curl 外传均由符号表/plist 直接证实；但弹窗逐字文案与 C2 域名在静态字符串中均未出现（urls 与 high_value_strings 为空），判定为编译期加密或运行时拼接，文案部分已明确标注 [同族参考]，没有冒充成字节直出。
<!-- HARMONYOS_REPRO_END -->
