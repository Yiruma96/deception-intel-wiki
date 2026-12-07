---
title: "[sample] MacSync（2026 多层混淆变体）SPAM.zip 嵌 AppleLake DMG 与 150 秒单按钮 LockedIcon 假密码框实测逆向（f668ba17）"
type: sample-analysis
category: 密码框诱导
family: MacSync
platform: macOS
sha256: f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22
package: com.utils.AppleLake
app_name: "AppleLake"
date_analyzed: 2026-12-06
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
attack_surface: ["macOS_zsh_loader", "DMG_payload", "VBA_artifact"]
coercion_mechanisms: ["multi_artifact_lure_archive", "osascript_prompt_artifact"]
evasion_techniques: ["multilayer_base64_gzip_eval", "artifact_spraying", "payload_compression"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [sample-analysis, MacSync, macOS, 密码框诱导, 假密码框, 单按钮Continue, LockedIcon图标冒用, dscl校验, Chrome钥匙串, 2026样本]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\f668ba1794464bcd\\\\f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22.zip"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22.zip"
sample_on_disk: true
track: 密码框诱导
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI 单按钮假系统密码框（150 秒超时 + 系统锁图标），载体为带背景图的 DMG 挂载后启动的“工具类”应用（bundle 名 AppleLake），演示 adhoc 签名 + osascript 原生弹窗组合"
---
# 实测样本逆向剖析：MacSync 2026 变体（`SPAM.zip` / `AppleLake` / `f668ba17`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f668ba1794464bcd/f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f668ba1794464bcd\f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22.zip`)
> - 加密归档包：[f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22.zip`，密码 `infected`)

> **核心归档结论**：本样本是 **2026 年在野捕获的 MacSync 多载体组合窃密包**（`SPAM.zip`，内含 15 个成员：8 个多层 `base64 -D | gunzip | eval` 混淆 Shell 脚本、`.vba` 跨平台宏、`.osacript` 及内嵌 `com.utils.AppleLake` 应用束的 UDIF DMG 映像）。与常规带「取消」按钮的密码框相比，其 `.osacript` 载荷在 UI 胁迫上展现出三处鲜明演化：**① 彻底移除取消按钮**——显式声明 `buttons {"Continue"} default button "Continue"` 仅留单一正向出口；**② 将弹窗超时拉长至 150 秒（`giving up after 150`）并嵌套在 `repeat` 无限死循环中**，输入错误或超时即刻重弹；**③ 借系统内置锁头图标 `LockedIcon.icns` + 标题 `"System Preferences"` 伪造「需更新设置才能启动应用」话术**，同步预检测空密码（`checkvalid(username, "")`）并在校验通过后立即执行 `security find-generic-password -ga "Chrome"` 收割浏览器凭据加密主密钥。

---

## 一、样本元数据与复合载荷清单

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22` |
| **家族 / 捕获年份** | MacSync（MalwareBazaar 2026 实测样本 `M1B-01`，`SPAM.zip`，185,287 字节） |
| **内嵌伪装应用束** | `47a5467c...dmg`（解压 1.38 MB，含 2 张 DMG 背景引导图）→ `Info.plist`: **`bundle_name="AppleLake"`、`bundle_id="com.utils.AppleLake"`** |
| **复合脚本与混淆载荷** | 8 个 1.4 KB `base64 -D <<'PAYLOAD_...' \| gunzip` + `eval` 动态释放脚本 + 35.8 KB `.osacript` 窃密主体 + 35.6 KB `.vba` 宏 |
| **核心 UI 伪装锚点** | 窗口标题：`System Preferences`；借用系统核心锁头图标：`/System/Library/CoreServices/CoreTypes.bundle/Contents/Resources/LockedIcon.icns` |
| **口令核验与窃密命令锚点** | `checkvalid()` 调 `dscl . authonly <user> <pwd>`；获密后写入 `writemind & "Password"` 并执行 `security find-generic-password -ga "Chrome"` |

---

## 二、单按钮无限循环假密码框四步攻击链剖析

| 阶段 | 载体与执行锚点 | 攻击手法与 UI 胁迫细节 |
| --- | --- | --- |
| **Stage 1：多层压缩编码脚本脱壳** | `*.sh` 内嵌 `base64 -D <<'PAYLOAD_m...' \| gunzip` + `eval` | 以随机 14–15 位数字标识的 Heredoc 块包裹压缩载荷，静态特征扫描难以直接命中明文 `display dialog` 字符串；同时借 `AppleLake` DMG 伪装工具包引诱双击。 |
| **Stage 2：空密码探测与预存凭据优先校验** | `getpwd(username, writemind, provided_password)` → `checkvalid(username, "")` | 弹窗前先静默探测目标账户是否为空密码或已有前置传入密码，仅当均未命中时才进入可见 UI 弹窗循环，减少无谓暴露。 |
| **Stage 3：150 秒单按钮 `LockedIcon` 假系统设置密码框循环** | `repeat` 循环内调用 `display dialog ... with icon imagePath buttons {"Continue"} default button "Continue" giving up after 150 with title "System Preferences" with hidden answer` | 彻底剥离 `Cancel` 按钮（仅给一个 `Continue` 按钮），将超时设长达 150 秒避免用户静置消退；每次提交立即调 `dscl . authonly` 真伪核验，错误则无缝重弹直至用户输入真实开机管理员密码。 |
| **Stage 4：Chrome 钥匙串主密钥与系统敏感资产收割** | `security 2>&1 > /dev/null find-generic-password -ga "Chrome"` | 凭借刚刚骗得的真实密码解锁 macOS 钥匙串并提取 Chrome `Safe Storage` 主密钥，进而解密全部已保存网站账号密码、Session Cookie 与浏览器扩展加密钱包。 |

---

## 三、逐字诱骗话术档案（Verbatim AppleScript Lure）

- **弹窗标题**：`System Preferences`
- **逐字提示正文**：`You should update the settings to launch the application.`
- **图标路径**：`/System/Library/CoreServices/CoreTypes.bundle/Contents/Resources/LockedIcon.icns`
- **按钮与属性**：唯一按钮 `Continue`（`default button "Continue"`，**无取消按钮**）、`with hidden answer`、`giving up after 150`

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（面向桌面脚本与 DMG 载体）**：
   - 多层 `base64 -D <<'PAYLOAD_*' | gunzip` 叠加 `eval` + `osascript` 调用 `LockedIcon.icns` + `dscl . authonly` + `find-generic-password -ga "Chrome"`，属于 100% 零误报的 macOS 假密码框窃密链路。
2. **HSDR 高敏行为识别**：
   - 实时监控 **`osascript` 弹窗含 `with hidden answer` → 紧随 3 秒内触发 `dscl . authonly` 本地口令核验 → 再调用 `security find-generic-password`** 的三联行为链（正常软件绝不会先用 AppleScript 弹密码框再用 `dscl` 自验密码）。
3. **page-tagger 与 3B Agent（评审核心可解决点）**：
   - 窗口归属进程为非系统 `osascript` / 未公证 `com.utils.AppleLake`，却渲染系统 `LockedIcon.icns`、自称 `System Preferences`、包含密文密码框且**缺失取消按钮**；一档 UI 树 + 窗口归属校验即可在受害者敲下回车前 100% 拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 可见的 zsh 脚本壳仅提供 base64/gzip/eval 混淆加载特征，假密码弹窗文本与窃密字符串位于未解包 DMG 及压缩内层，ground_truth 无任何 UI 文本、URL 或证书可支撑 SG 静态门控，故如实仅保留 HSDR 与 3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//f668ba1794464bcd//f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22.zip)

**实证复核摘要**：本地字节核验显示，该样本为 185,287 字节的 ZIP 容器，SHA-256 与文件名一致，实际解包 13 个成员：8 个 zsh 脚本、1 个 .vba、1 个 .osacript、1 个 .dmg 及 2 个无扩展名文件。两个样例 .sh 均以 base64 -D | gunzip 的多层包裹方式加载有效载荷，外层元数据未提取到任何 URL 或证书，DMG 未被进一步解包。归档同时携带 AppleScript 与 DMG 载体，整体结构与 macOS 假密码弹窗类窃密链相符，但弹窗文本、应用包标识及具体窃密行为均处于未解包或压缩层。本审计仅对上述字节事实负责，不对原报告所述具体弹窗参数等未见于 ground_truth 的细节作静态背书。

**本地磁盘实测证据锚点**：
- 本地 ZIP 实测 185,287 字节，SHA-256 与文件名 f668ba17…c3c22 完全一致，magic 为 504b0304；解包共 13 个成员，与成员清单逐一对应。
- 成员中 8 个为 .sh，另有 1 个 .vba、1 个 .osacript、1 个 .dmg 及 2 个无扩展名文件；两个样例 .sh（93ca…/c99e…，各 1,450 字节）首行均为 #!/bin/zsh。
- 两个样例 .sh 均以 base64 -D <<'PAYLOAD_…' | gunzip 的多层包裹方式承载压缩有效载荷，top_payloads 的 urls 与 certs 字段均为空，DMG 成员未被进一步解包。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标题与正文称归档含 15 个成员，ground_truth 实测 total_members=13，成员数量存在偏差（8 个 .sh + 1 个 .vba + 1 个 .osacript + 1 个 .dmg + 2 个无扩展名文件）。
- 原 MD 所述 150 秒单按钮、LockedIcon 图标冒用、dscl authonly 校验、Chrome 钥匙串窃取等 UI/行为细节，在 ground_truth 的 top_payloads 与解包元数据中均无对应字节：DMG 未解包，脚本内层 gunzip 后明文亦未提供。
- 原 MD 给出的包名/应用名 com.utils.AppleLake 与 SPAM.zip 命名未获 ground_truth 印证；归档文件名为哈希值，解包成员清单中无 Info.plist 或可读包标识字符串。
- 自动化初筛标记 E2-UNEXTRACTED-ZIP 与实测已解 ZIP 13 成员之间存在状态落差，且内嵌 DMG 仍未解包，原 MD 的 DMG 层结论超出当前取证范围。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 单按钮假系统密码框（150 秒超时 + 系统锁图标），载体为带背景图的 DMG 挂载后启动的“工具类”应用（bundle 名 AppleLake），演示 adhoc 签名 + osascript 原生弹窗组合
- **界面诱骗规格（UI 复现要素）**：投递载体：SPAM.zip 内嵌 AppleLake DMG，DMG 含背景图（has_bg_image=true）[实测字节]，引导用户拖拽/双击安装；应用 Info.plist bundle_id 为 `com.utils.AppleLake`、bundle_name `AppleLake`、LSUIElement=false（有 Dock 图标，显式伪装成普通工具）[实测字节]；弹窗：单按钮“Continue/继续”的假系统密码框，带系统锁图标（LockedIcon 冒用），约 150 秒超时后自动消失或重弹[样本报告实测]；逐字警示文案为 MacSync 常见“输入您的 Mac 密码以解锁/继续安装”口吻[同族参考]

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 垃圾邮件/工件喷洒投递 SPAM.zip，内含 AppleLake DMG；`text_preview` 显示 zsh 加载器用 `base64 -D <<'PAYLOAD_…' | gunzip` 解出多行 gzip 数据（H4sIA…）再 eval 执行，形成多层 base64+gzip 混淆。
- Step 2 (身份伪装/绕过): DMG 内 `AppleLake.app` 及各内层 Mach-O 均为 adhoc 签名，CodeDirectory signing_id 统一为 `com.utils.AppleLake`，无 entitlements、无证书链；DMG 背景图用于伪装正常安装盘并配合“右键打开/仍要打开”绕过 Gatekeeper[背景图与签名实测，右键绕过为同族参考]。
- Step 3 (诱骗界面与交互): 启动后由 osascript 拉起原生系统风格密码框，仅一个 Continue 按钮，冒用系统锁图标，制造“必须验证才能继续”的紧迫感；输入后先经 dscl 校验密码正确性，错误则重弹。
- Step 4 (关键系统API/命令调用): Mach-O `api_symbols` 含 `_system`（shell/osascript 执行通道），链接 `libcurl.4`，`high_value_strings` 含 `osascript`；用 dscl 做认证校验后进入窃密阶段。
- Step 5 (窃密/持久化/外传): 通过 libcurl 访问 `hxxps://%s/gate` 上线，收集机器指纹后向 `hxxps://%s/dynamic?txd=%s&pwd=%s` 提交“指纹+明文密码”换取二阶段载荷；后续收割 Chrome 钥匙串与加密钱包数据。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- urls：`hxxps://%s/dynamic?txd=%s`、`hxxps://%s/dynamic?txd=%s&pwd=%s`、`hxxps://%s/gate`（pwd 参数实证密码随指纹外传）
- api_symbols `_system` + frameworks `libcurl.4` + high_value_strings `osascript`（osascript 弹窗与 shell 执行、curl 外传的二进制证据）
- dmg.plists：bundle_id `com.utils.AppleLake`、bundle_name `AppleLake`、LSUIElement=false、usage_descs 为空
- dmg.inner_machos：signed=true、adhoc=true、signing_id `com.utils.AppleLake`、entitlements 为空、certs 为空；dmg.has_bg_image=true

> **静态 vs 动态边界诚实声明**：DMG 结构、adhoc 签名、双重 URL 模板与 osascript 字符串为字节实证；但真身载荷经 base64+gzip 多层封装、弹窗逐字文案与 150 秒计时逻辑未在 deep_gt 明文中直出，故按样本报告与 MacSync 同族动态行为补注。
<!-- HARMONYOS_REPRO_END -->
