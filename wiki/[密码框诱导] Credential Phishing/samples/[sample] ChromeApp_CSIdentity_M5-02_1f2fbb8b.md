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
parent_event: "../[事件] macOS假浏览器更新DMG借LockedIcon与CSIdentity本地口令校验API绕过dscl监控窃取钥匙串与钱包.md"
attack_surface: macOS_FakePasswordBox
coercion_mechanisms: [system_masquerade, dockless_lsuielement, delayed_surprise_prompt]
evasion_techniques: [csidentity_native_password_oracle, zero_dscl_zero_osascript, bundle_id_mismatch]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, macOS, 密码框诱导, 假密码框, CSIdentityAuthenticateUsingPassword, 零dscl校验, LSUIElement隐身, Chrome假更新, 2024样本]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362.zip"
sample_on_disk: true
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
