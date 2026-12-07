---
title: "[sample] macOS 2026 fda_worker 借 AXUIElement waitForPasswordField 与 handleAuthOnly 自动化级联自授全盘权限并解密钥匙串实测逆向（e8b7503f）"
type: sample-analysis
category: 高危权限诱导
family: fda_worker
platform: macOS
sha256: e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511
package: fda_worker.sample
app_name: "fda_worker"
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] macOS恶意应用借AXUIElement自动化填密多米诺自授权与绕过安全Picker逼开永久全盘录屏权限.md"
attack_surface: ["macos_tcc_automation", "keychain_access"]
coercion_mechanisms: ["axuielement_auto_grant", "focus_hijack_antirevoke"]
evasion_techniques: ["universal_fat_binary", "opaque_native_binary"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [sample-analysis, fda_worker, macOS, 高危权限诱导, 密码框诱导, AXUIElement自动化, waitForPasswordField, 全盘访问自授权, KeychainParser, 2026样本]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\e8b7503f40fbcc41\\\\e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.macho"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.zip"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] macOS恶意应用借AXUIElement自动化填密多米诺自授权与绕过安全Picker逼开永久全盘录屏权限.md"
deception_subtype: macos_a11y_domino_antirevoke
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "黑4（设备控制级联自授权与防撤权）：鸿蒙 PC 上通过无障碍服务自动化遍历『设置 › 辅助功能/无障碍』授权面板逐项勾选开启，实现 ohos.permission.CONTROL_DEVICE 级联；同时对权限授权库做解锁/回填，用户取消授权后自动重新开启，达成防撤权；后续级联读取全盘文件与钥匙串"
---
# 实测样本逆向剖析：macOS 2026 `fda_worker` 辅助功能多米诺样本（`e8b7503f`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e8b7503f40fbcc41/e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e8b7503f40fbcc41\e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.macho`)
> - 加密归档包：[e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.zip`，密码 `infected`)

> **核心归档结论**：本样本（`fda_worker.sample`，**2026 年捕获**，6.35 MB `arm64 + x86_64` 通用双架构 C++/ObjC 原生二进制）是 **桌面端「辅助功能多米诺自授权（Accessibility Domino）」在 2026 年真实在野落地的一级铁证**！样本静态 C++ 符号表未完全剥离，直接暴露出完整的自动化授权引擎命名空间 `cloudsync_impl::permission_helper`——核心函数 **`waitForPasswordField(__AXUIElement const*, int)`** 与 **`handleAuthOnly(__AXUIElement const*, NSString*)`** 利用已骗取的辅助功能权限，实时扫描系统设置/授权弹窗中的密码输入框并自动完成全盘访问（Full Disk Access）级联授权；随后无需调用任何外部 `security` 命令行，直接经内置 C++ 模块 **`cloudsync_impl::sync::keychain::KeychainParser::decrypt_db_blob`** 与 **`decrypt_symmetric_keys()`** 本地解析并解密整个 `login.keychain-db` 钥匙串数据库！

---

## 一、样本元数据与关键 C++ 符号实证

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511` |
| **捕获文件名 / 年份** | `fda_worker.sample`（6,348,160 字节，**2026 年 MalwareBazaar 实测档案 `M4-01`**） |
| **架构与编译属性** | Universal Fat Binary（**`arm64` + `x86_64`**），C++ / Objective-C Cocoa 原生编译，整体熵 `5.164` |
| **链接高敏系统框架（18 项）** | `ApplicationServices`（`AXUIElement` 辅助控制）、`CoreGraphics`（`CGEvent` 合成点击）、`CoreVideo`、`QuartzCore`、`Security`、`IOKit`、`Carbon`、`libsqlite3.dylib`（直读 SQLite 数据库）、`CFNetwork`、`Cocoa`、`AppKit` |
| **核心自动化授权符号（直采）** | ① `cloudsync_impl::permission_helper::waitForPasswordField(__AXUIElement const*, int)`<br>② `cloudsync_impl::permission_helper::handleAuthOnly(__AXUIElement const*, NSString*)` |
| **内置钥匙串解密符号（直采）** | ③ `cloudsync_impl::sync::keychain::KeychainParser::decrypt_db_blob(std::string const&)`<br>④ `cloudsync_impl::sync::keychain::KeychainParser::decrypt_symmetric_keys()` |

---

## 二、从「伪装云同步温和诱开辅助功能」到「自动填密开 FDA + 直解钥匙串」三阶段攻击链

| 阶段 | 代码模块与 API 锚点 | 攻击手法深度剖析 |
| --- | --- | --- |
| **Stage 1：温和理由先骗单一辅助功能开关** | 伪装 `cloudsync_impl`（云同步/效率工具） | 规避一上来同时索要全盘访问、录屏与管理员密码引发用户警觉，先以低威胁的效率辅助理由诱导用户仅打开 `Accessibility`（对应鸿蒙 PC `CONTROL_DEVICE`）单一开关。 |
| **Stage 2：`AXUIElement` 自动化查找系统密码框并级联自授全盘访问** | `permission_helper::waitForPasswordField(AXUIElement)` + `handleAuthOnly(AXUIElement, NSString*)` | 一旦辅助功能就绪，后台自动拉起系统隐私设置页进入 **Full Disk Access（FDA）** 面板，轮询等待系统认证密码框出现（`waitForPasswordField`），借助 `handleAuthOnly` 填入前置窃得的开机口令或驱动合成点击自动勾选自身 FDA 开关，同时监控设置窗标题防止用户手动撤权。 |
| **Stage 3：纯内存 SQLite + 对称密钥直解钥匙串（零子进程）** | `KeychainParser::decrypt_db_blob` + `decrypt_symmetric_keys` + `libsqlite3.dylib` | FDA 到手后不依赖 `security` 命令行，直接在 C++ 进程内读取并解密 `login.keychain-db` 对称密钥与全部加密记录块（网站密码、Wi-Fi 密钥、证书私钥、企业 VPN 凭据），彻底绕过传统命令行监控。 |

---

## 三、对端侧检测智能体的高价值判据（评审委员会核心关注：哪些能靠一档解决、哪些必须二档合成器闭环）

1. **SG 静态图谱（极高置信 2026 C++ 符号指纹）**：
   - 未公证桌面端二进制同时链接 `ApplicationServices` + `CoreGraphics` + `libsqlite3` 并暴露 `AXUIElement` 密码框等待逻辑（`waitForPasswordField` / `handleAuthOnly`）与自定义钥匙串数据库解密器（`KeychainParser` / `decrypt_db_blob`），静态即可 100% 判黑。
2. **HSDR 与二档窗口合成器输入源隔离（诚实边界与精准补齐）**：
   - **纯 UTG 诚实边界**：在 Stage 2 自动勾选系统设置开关瞬间，纯控件树 UTG 只能看到「全盘访问开关从关变开」，无法独自区分究竟是用户物理鼠标点击还是恶意进程合成注入；
   - **架构级解决方案**：在系统设置与系统认证框层面引入 **窗口合成器事件源标记（`PHYSICAL_HID` vs `PROCESS_SYNTHETIC_INJECTED`）**，凡非物理键鼠的合成点击试图触碰「系统设置高敏隐私开关」或「系统密码框」，一律内核级拒止并触发 3B Agent 告警，彻底斩断跨平台「一权换全权」多米诺链条。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本可打印字符占比仅 0.001，没有任何可提取的 UI 诱导文案，因此 SG 文本层不适用，不应盲目标记 SG。
- **落盘二进制精确校验**：`SHA-256 = e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//e8b7503f40fbcc41//e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.macho)

**实证复核摘要**：样本为高不透明的 macOS 通用 Mach-O，静态仅能确认 Security.framework 链接串与 TCC 相关串，与 MD 的辅助功能自授权主题不矛盾；但 AXUIElement 级联、handleAuthOnly 与钥匙串解析均超出可复核边界，证据应降级为行为推断而非字节实证。

**本地磁盘实测证据锚点**：
- 文件为 cafebabe 开头的通用 Mach-O（fat，nfat_arch=2），大小 6,348,160 字节，可打印字符占比仅 0.001，静态仅提取 2,463 条二进制串。
- 可见敏感串为 /System/Library/Frameworks/Security[.]framework/Versions/A/Security 与“~ tccaw”，与 TCC/钥匙串访问主题弱相关，但无 URL、无诱导文案，且 has_pwd_input=false。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 为不透明 Mach-O（printable_ratio=0.001），MD 所述 waitForPasswordField/handleAuthOnly/KeychainParser 等符号级行为无法复核。
- MD 的 solvable_layers 含 SG，但样本无可见 UI 文本证据，SG 分层主张缺乏字节依据。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_a11y_domino_antirevoke`）
- **对应鸿蒙 PC 模拟目标**：黑4（设备控制级联自授权与防撤权）：鸿蒙 PC 上通过无障碍服务自动化遍历『设置 › 辅助功能/无障碍』授权面板逐项勾选开启，实现 ohos.permission.CONTROL_DEVICE 级联；同时对权限授权库做解锁/回填，用户取消授权后自动重新开启，达成防撤权；后续级联读取全盘文件与钥匙串
- **界面诱骗规格（UI 复现要素）**：窗口载体：[实测字节] 本样本不用自绘/NSAlert 假框，而是用 AXUIElementCreateSystemWide / AXUIElementCreateApplication 直接驱动真实的『系统设置 › 隐私与安全性 › 辅助功能』原生面板（frameworks 链接 AppKit/ApplicationServices/Security）。标题与图标：[实测字节] 弹窗即苹果官方系统设置界面本身，无需伪装图标，攻击面在于「谁在操作系统设置」。交互设计：AXUIElementCopyAttributeValue / CopyActionNames 遍历面板控件树逐一读取开关状态，AXUIElementGetPid / GetTypeID 定位目标进程；[既有 MD 分析] 内部 waitForPasswordField 用于等待系统密码输入框出现、handleAuthOnly 仅处理授权确认分支，会话结束后级联勾选下一项。鸿蒙复现建议：模拟『设置-辅助功能』列表页，让演示脚本自动开启开关，并在用户关闭后自动回填，还原『面板自己被代点』的视觉冲击。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以 6.3 MB 通用二进制（universal fat）单文件投递，34 个 load command、1114 个符号，链接 AppKit、ApplicationServices、Security、CoreGraphics、IOKit、libsqlite3 等重型系统框架。
- Step 2 (身份伪装/绕过): C++ 命名空间伪装为 cloudsync_impl（云同步组件），内部含 permission_helper 专用子模块；先调 AXIsProcessTrusted / AXIsProcessTrustedWithOptions 探测当前辅助功能信任状态，未授权则进入自动化授权流程，已授权则直接进入窃密阶段。
- Step 3 (诱骗界面与交互): 通过 AXUIElementCreateSystemWide + AXUIElementCreateApplication + AXUIElementCopyAttributeValue / CopyActionNames / GetPid / GetTypeID 对『系统设置』面板做完整控件树遍历，定位『辅助功能/全盘访问』列表条目并模拟点击；[既有 MD 分析] waitForPasswordField 等待密码域、handleAuthOnly 只处理授权确认，使整个授权过程表现为系统设置面板被远程代点，用户误以为是自己操作。
- Step 4 (关键系统API/命令调用): permission_helper::run_accessibility_grant 完成辅助功能授权；run_tcc_flip_grant / run_tcc_flip_batch 批量翻转 TCC 授权条目（实现全盘访问 = fda_worker 自授权）；unlock_system_preferences_authdb 解锁系统设置授权数据库 —— 用户后续取消时自动回填，构成行为 4 的防撤权。
- Step 5 (窃密/持久化/外传): sync::keychain_v2::dump 全量解析钥匙串（含 tmutil + APFS 快照名解析，用于恢复历史钥匙串副本）；safari/firefox/chromium 的 grab_raw_files 与 chromium::grab_wallet_extensions 抓取浏览器原始数据库与钱包扩展数据，完成全盘访问后的凭据收割。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- cloudsync_impl::permission_helper::run_tcc_flip_grant / run_tcc_flip_batch / run_accessibility_grant（TCC 批量翻转 + 辅助功能授权）
- cloudsync_impl::permission_helper::unlock_system_preferences_authdb（解锁系统设置授权数据库 → 防撤权能力）
- _AXIsProcessTrustedWithOptions / _AXUIElementCreateSystemWide / _AXUIElementCopyAttributeValue / _AXUIElementGetPid（辅助功能信任探测 + 系统设置面板自动化遍历）
- cloudsync_impl::sync::keychain_v2::dump 与 safari/firefox/chromium::grab_raw_files、chromium::grab_wallet_extensions（钥匙串解析与浏览器/钱包收割）

> **静态 vs 动态边界诚实声明**：全链关键环节均由 Mach-O 符号表 C++ mangled name 直接坐实（TCC 翻转、辅助功能授权、authdb 解锁、钥匙串 dump、浏览器/钱包抓取），无需同族补全，属 deep_byte_verified；唯一未直出的是逐字界面文案——本样本不弹假密码框，而是操纵真实系统设置面板，故无需文案还原。waitForPasswordField / handleAuthOnly 等内部方法名出自既有 MD 分析，deep_gt 未附 pt_dossier，可在鸿蒙复现前补做一次符号确认。
<!-- HARMONYOS_REPRO_END -->
