---
title: "[sample] macOS_FakeSafari652_2024Dec_10MBBrowserUpdateDMG_748581bf（2024-12-17 仿苹果原生Safari浏览器更新Safari_6.52.dmg：10.7MB无公证DMG违背Safari仅随系统更新铁律）"
category: 高危权限诱导
platform: macOS
family: FakeSafari-DMG
sha256: 748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2
archive_sha256: 149a344e3004c1d36f5031d95de32ae06034b0769832800eb085641cd02b2b27
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\748581bf2586b76e\\748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_fake_update_dmg_lure", "unsigned_gatekeeper_bypass", "opaque_macho_payload"]
coercion_mechanisms: ["fake_native_update_lure"]
evasion_techniques: ["unsigned_dmg_gatekeeper_bypass", "absent_certificate_chain"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案.md"
deception_subtype: macos_gatekeeper_dmg_bypass
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "Gatekeeper·DMG侧载安装绕过"
harmony_demo_mapping: "黑Gatekeeper·鸿蒙PC侧载仿冒系统更新：构造 HAP，包名与应用名冒充「系统浏览器更新」（仿 Safari_6.52），安装页使用自定义背景图与仿系统更新布局；因其未上架应用市场签名，触发「未知来源应用/纯净模式」拦截，诱导用户进入 设置→安全→外部来源应用安装 关闭管控并选择「仍要安装」；首启后以 ArkWeb 容器渲染仿系统更新/下载页面，并具备全屏覆盖与隐藏宿主应用能力。对应演示 ohos 外部来源安装管控绕过 + 系统组件身份冒充 + 全屏伪装。"
---
# [sample] macOS_FakeSafari652_2024Dec_10MBBrowserUpdateDMG_748581bf（2024-12-17 仿苹果原生Safari浏览器更新Safari_6.52.dmg：10.7MB无公证DMG违背Safari仅随系统更新铁律）

> **一句话画像**：**2024-12-17** 捕获的仿苹果原生浏览器更新实样 **`Safari_6.52.dmg`**（10.70 MB 无公证 DMG）：苹果 Safari 浏览器**仅通过 macOS 系统软件更新机制分发，官方从未以第三方下载 `.dmg` 形式提供独立更新**（且 2024 年底 Safari 已至 v18，绝非 `6.52`），攻击者借助 10.7 MB 逼真体量诱骗不熟悉机制的 Mac 用户挂载安装并窃取密码。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/DMG` / `FakeSafari-DMG` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Safari_6.52.dmg` / `2024-12-17` / `10,695,965` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `dmg` |
| 本地解包实体路径 | [748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/748581bf2586b76e/748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\748581bf2586b76e\748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.dmg`) |
| 本地加密归档包（密码 `infected`） | [748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案]] |

## 2. 实际攻击手法与静态逆向实证

- **利用“系统内置应用永不以独立 DMG 分发”的架构铁律**：涵盖 `Safari*.dmg`、`Finder.app`（Wave 34 `9695e8fd`）与 `System Settings` 仿冒，端侧 `SG` 可凭系统组件白名单实现 100% 零误报静态截杀。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_apple_native_app_update_dmg, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`fake_safari_browser_standalone_update_lure`
  - 规避与对抗特征：`10_7mb_unsigned_safari_dmg, fabricated_outdated_safari_6_52_version`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接阻断任何以独立 `.dmg` 形式分发的 `Safari*.dmg` 外部下载文件（零误报系统常识规则）。
  - **HSDR（高敏行为识别）**：拦截挂载执行后弹假密码框及读取真实 Safari `Cookies.binarycookies` 与历史记录。
  - **page-tagger / 3B-Agent**：在网页弹出“Safari 浏览器需要下载 DMG 更新”时即刻判定欺诈并阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 未提取到任何行为明文（scripts/urls 为空，仅命中一处 Security[.]framework 引用），缺少 SG 静态判定的明文锚点，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/748581bf2586b76e/748581bf2586b76e9cbe550678dcbebde4ec56d1d9fa6bb8c3877878bc8a8fc2.dmg)

**实证复核摘要**：本地字节仅证实该 10.7 MB DMG 可解包为 24.85 MB 文件系统与 3 个 Mach-O 组件，且无证书链、无内嵌脚本、无 URL，除 System Security.framework 一处引用外提取不到任何行为字符串。因此『仿 Safari 6.52 更新诱饵』与『假密码框/窃密』等行为断言均无法由 ground_truth 证实，目前只能作为待验证情报保留。样本处于静态不透明边界：SG 无明文锚点、page-tagger 无页面载体，仅能以 HSDR/3B-Agent 的镜像与安装边界兜底，建议补充 Mach-O 深度字符串/符号抽取后再下行为定性。

**本地磁盘实测证据锚点**：
- 本地实测 SHA-256 与落盘一致，DMG 为 10,695,965 字节（外层 zlib 流魔数 78da 起头），解包成功（types 0x2/0x80000005/0xffffffff），解压后 24,851,456 字节、含 3 个 Mach-O
- 解包产物 plists=[]、scripts=[]、urls=[]、certs=[]，仅命中 `/System/Library/Frameworks/Security[.]framework/Versions/A/Security` 一处框架引用
- 除上述框架串外未提取到任何可供静态判定的行为明文，窃密/假密码框/品牌诱饵均无法由本地字节证实

**自查纠偏记录（较旧版报告修正项）**：
- 自动化初筛标记 E2-UNEXTRACTED-DMG 与 ground_truth（unpacked_dmg.status=ok，含 3 个 Mach-O）相矛盾，实际已成功解包
- 标题中的『Safari 6.52』品牌仿冒与『假密码框/窃密』等行为断言在解包产物中无任何明文、脚本或 URL 佐证
- solvable_layers 的 SG 与 page-tagger 缺乏依据：无行为明文锚点，且 DMG 非网页/Block 载体
- 『无公证/未签名』仅由 certs=[] 间接支持，未提取到签名或公证字段
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`Gatekeeper·DMG侧载安装绕过`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_gatekeeper_dmg_bypass`）
- **对应鸿蒙 PC 模拟目标**：黑Gatekeeper·鸿蒙PC侧载仿冒系统更新：构造 HAP，包名与应用名冒充「系统浏览器更新」（仿 Safari_6.52），安装页使用自定义背景图与仿系统更新布局；因其未上架应用市场签名，触发「未知来源应用/纯净模式」拦截，诱导用户进入 设置→安全→外部来源应用安装 关闭管控并选择「仍要安装」；首启后以 ArkWeb 容器渲染仿系统更新/下载页面，并具备全屏覆盖与隐藏宿主应用能力。对应演示 ohos 外部来源安装管控绕过 + 系统组件身份冒充 + 全屏伪装。
- **界面诱骗规格（UI 复现要素）**：[实测字节] DMG 挂载窗口带自定义背景图（deep_gt dmg.has_bg_image=true，解包 32,806,912 字节），呈典型「拖拽到 Applications」安装布局；内层为 Wails（Go + WKWebView）应用，ObjC 类 WailsAlert 及 MessageDialog、OpenFileDialog、SaveFileDialog 方法表明具备原生弹窗与文件选择能力，startFullscreen/HideApplication/HideMouse 表明可全屏伪装并隐藏宿主。[归档命名实证] 文件名为 Safari_6.52.dmg，版本号 6.52 冒用苹果 Safari 更新。[同族参考] FakeSafari 假更新 DMG 家族惯用文案为「Safari 更新可用」「正在下载 Safari 6.52…」，配 Apple/Safari 图标与蓝色「更新/安装」按钮，引导右键打开或系统设置「仍要打开」以绕过 Gatekeeper。因 Mach-O high_value_strings 为空，逐字弹窗文案无法静态直出，复现时请按同族参考设计 UI 并在报告中标明参考来源。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 10.7MB 无公证 DMG 以 Safari_6.52.dmg 命名，冒充苹果原生浏览器更新；「Safari 仅随系统更新分发」本身即识别破绽，用作社工诱饵。
- Step 2 (身份伪装/绕过): 双架构 Mach-O 均未签名（code_sig.signed=false，signing_id 为空，无证书链与 Entitlements），首启触发 Gatekeeper「无法验证开发者」，诱导用户右键打开或在系统设置中点击「仍要打开」完成绕过；DMG 自定义背景图强化「官方安装包」观感。
- Step 3 (诱骗界面与交互): 运行 Wails/WebKit 外壳，ObjC 类 WailsAlert 与 MessageDialog、OpenFileDialog、SaveFileDialog 方法提供原生弹窗与文件选择能力；[同族参考] 家族样本通常以 WKWebView 渲染仿 Safari 更新/下载页，弹出「更新」按钮诱导点击，具体逐字文案处于静态缺失边界。
- Step 4 (关键系统API/命令调用): 链接 WebKit（WKWebView 承载诱骗页面）、Security（钥匙串/签名相关）、AppKit/Cocoa/CoreGraphics/UniformTypeIdentifiers；Wails 方法 startFullscreen、HideApplication、HideMouse、setHideOnClose: 与 singleInstanceLockEnabled 表明可全屏覆盖伪装、隐藏宿主并单实例驻留。静态 api_symbols 为空，精确调用图需动态确认。
- Step 5 (窃密/持久化/外传): 本样本静态未见明文 URL/C2 与高价值窃取字符串；[同族动态行为参考] FakeSafari 假更新 DMG 常最终投递 AMOS 系信息窃取载荷（浏览器 Cookie、钥匙串、钱包），但本条外传链未经静态证实，Benchmark 复现时按「假更新诱导→授权或输入→窃取外传」设计并标注同族参考。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- deep_gt.dmg.inner_machos 双架构（x86_64/arm64）code_sig.signed=false，signing_id 为空，entitlements 与 certs 均为空，即完全无签名无公证
- arm64 Mach-O 导入框架：AppKit、Cocoa、Foundation、WebKit、Security、CoreGraphics、UniformTypeIdentifiers（Wails + WKWebView 外壳特征）
- arm64 ObjC 类 WailsAlert 及方法 MessageDialog:::::::::::、OpenFileDialog:::::::::::、SaveFileDialog:::::::、startFullscreen、HideApplication、HideMouse、setHideOnClose:
- deep_gt.dmg.has_bg_image=true、decompressed_bytes=32806912；x86_64/arm64 sym_count 分别为 401/402，但 api_symbols、high_value_strings、urls 均为空；dmg_strings 仅含 Go 运行时类型元数据片段

> **静态 vs 动态边界诚实声明**：本地字节直接证实：DMG 含自定义背景图、内层为双架构 Wails/WebKit 应用、完全无签名无公证，且 ObjC 方法表具备原生弹窗/全屏/隐藏能力。静态边界：两架构 api_symbols、high_value_strings、URL 与解密脚本均为空，弹窗逐字文案与最终窃密外传链无法纯静态还原，相关环节已显式标注为同族动态行为参考。
<!-- HARMONYOS_REPRO_END -->
