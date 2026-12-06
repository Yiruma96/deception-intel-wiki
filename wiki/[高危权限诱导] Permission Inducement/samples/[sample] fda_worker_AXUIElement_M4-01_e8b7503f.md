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
parent_event: "../[事件] macOS恶意应用借AXUIElement自动化填密多米诺自授权与绕过安全Picker逼开永久全盘录屏权限.md"
attack_surface: macOS_TCC_AccessibilityDomino
coercion_mechanisms: [soft_initial_a11y_lure, axuielement_auto_grant_domino, antirevoke_focus_hijack]
evasion_techniques: [universal_arm64_x86_64_cpp_binary, axuielement_password_field_automation, native_keychain_db_parser]
solvable_layers: [SG, HSDR, 3B-Agent]
tags: [sample-analysis, fda_worker, macOS, 高危权限诱导, 密码框诱导, AXUIElement自动化, waitForPasswordField, 全盘访问自授权, KeychainParser, 2026样本]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e8b7503f40fbcc41\\e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.zip"
sample_on_disk: true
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
