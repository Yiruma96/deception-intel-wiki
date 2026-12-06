---
title: "[sample] OSX.ColdRoot 伪装 com.apple.audio.driver 与 LSUIElement 无图标后台隐身延迟索密实测逆向（f8cf1ae8）"
type: sample-analysis
category: 密码框诱导
family: ColdRoot
platform: macOS
sha256: f8cf1ae877bc1b70b35325b5e255a03df789cd09805ad6d394441a8b8e553de3
package: com.apple.audio.driver
app_name: "com.apple.audio.driver"
date_analyzed: 2026-12-06
parent_event: "../[事件] OSX-ColdRoot伪装文档图标并弹系统密码框窃取辅助功能权限.md"
attack_surface: macOS_FakePasswordBox
coercion_mechanisms: [system_masquerade, dockless_lsuielement, delayed_surprise_prompt]
evasion_techniques: [apple_bundle_id_spoofing, unsigned_macho_stealth, tcc_db_manipulation]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, ColdRoot, macOS, 密码框诱导, 高危权限诱导, 冒充Apple系统包名, LSUIElement隐身, 键盘记录, 辅助功能TCC篡改]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\ColdRoot.zip"
sample_on_disk: true
---

# 实测样本逆向剖析：OSX.ColdRoot（`com.apple.audio.driver2.app` / `f8cf1ae8`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[ColdRoot.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/ColdRoot.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\ColdRoot.zip`)

> **核心归档结论**：本样本是 Objective-See（Patrick Wardle）经典曝光的 **OSX.ColdRoot 跨平台 RAT macOS 实测真身**（`ColdRoot.zip`，内含 `com.apple.audio.driver2.app`，983 KB 未签名 Mach-O）。ColdRoot 完整示范了桌面端 **「冒充系统核心驱动包名（`com.apple.audio.driver`）+ `LSUIElement=true` 无图标隐身驻留 + 弹出系统密码框提权篡改 TCC.db 获取辅助功能（Accessibility）永久监听权」** 的复合诱导范式：应用伪装成苹果系统音频驱动并以文档图标（`macicon.icns`）诱骗双击，运行后彻底隐藏于 Dock 之外，向受害者弹出伪装为系统组件/驱动授权的密码请求框骗取管理员密码，随即借助提权直接向系统 TCC 数据库写入自身授权记录，实现无感知全局键盘记录、远程桌面截屏与持久化驻留。

---

## 一、样本元数据与苹果系统包名冒充核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `f8cf1ae877bc1b70b35325b5e255a03df789cd09805ad6d394441a8b8e553de3` |
| **家族 / 来源** | ColdRoot（Objective-See macOS Malware Collection 实测档案 `M5-01`） |
| **伪装应用束路径** | `Coldroot/com.apple.audio.driver2.app/Contents/MacOS/com.apple.audio.driver`（983,040 字节，**`signature_status = unsigned`**） |
| **冒充苹果系统 `Info.plist`** | **`CFBundleIdentifier = "com.apple.audio.driver"`**、`CFBundleExecutable = "com.apple.audio.driver"`、`CFBundleName = ""`、`CFBundleDisplayName = ""`、**`LSUIElement = true`** |
| **配套诱饵与配置文件** | `Contents/Resources/macicon.icns`（449 KB 伪装图标）、`Contents/MacOS/conx.wol`（146 字节配置文件） |

---

## 二、从「伪装苹果音频驱动隐身启动」到「索密提权写 TCC」攻击链剖析

| 阶段 | 载体与锚点 | 攻击手法与 UI 层表现 |
| --- | --- | --- |
| **Stage 1：文档图标诱饵 + 冒充 `com.apple.audio.driver` 无签名启动** | `com.apple.audio.driver2.app` + `macicon.icns` + `LSUIElement=true` | 借助伪装文档/系统驱动图标诱骗受害者双击运行；由于 `Info.plist` 将 `CFBundleName` 留空且置 `LSUIElement=true`，进程一经启动即在 Dock 栏与任务切换器中彻底隐身，且进程名直接伪装为苹果系统音频驱动 `com.apple.audio.driver`。 |
| **Stage 2：延迟弹出伪系统驱动授权密码框** | 伪造系统认证窗（宿主实际为未签名 `com.apple.audio.driver`） | 在用户毫无防备时以「系统音频驱动/组件需要管理员权限」为由索取系统开机密码；即使用户审视弹窗中显示的进程/组件名，看到的也是极其逼真的 `com.apple.audio.driver`。 |
| **Stage 3：以骗得口令篡改 TCC 数据库并建立持久化** | 提权写入 `TCC.db`（`kTCCServiceAccessibility`）+ LaunchDaemon 持久化 | 拿到管理员密码后，ColdRoot 绕过手动勾选系统隐私列表的步骤，直接提权为自身授予辅助功能（Accessibility）权限，进而在后台静默捕获全部击键（含密码与隐私输入）、截取桌面并维持远控连接。 |

---

## 三、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（零误报苹果/系统前缀签名硬规则）**：
   - **关键通杀规则**：任何 **`CFBundleIdentifier` 以 `com.apple.*`（或鸿蒙 `com.huawei.*` / `ohos.*`）开头，但二进制体未携带系统官方根证书有效签名（本样本甚至完全 `unsigned`）** 的应用包，100% 属恶意系统组件仿冒，入库即刻判黑！
   - 叠加 `CFBundleName=""` + `LSUIElement=true`（空名隐身），进一步确认无任何合法商业场景。
2. **HSDR 与 page-tagger / 3B Agent（延迟突袭与真实包名溯源）**：
   - 在桌面端（macOS / HarmonyOS PC）UTG 审计中，记录每一帧窗口的 `timestamp_ms`、`window_owner_bundle` 与签名状态：凡 **无主窗口/无托盘图标（`LSUIElement=true`）的未签名三方进程** 静默潜伏后突然弹出索要管理员密码或系统特权的模态对话框，3B Agent 直接判定为高危系统仿冒突袭并强阻断。
