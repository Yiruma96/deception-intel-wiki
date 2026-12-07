# SecurityWeek RatHat `SessionInstaller` 绕过受限设置与 Go 代理 FRP 持久化架构

- **追踪批次**：`Hop 217A`（v8.5.5）
- **涉及地区**：全球（Android 金融与移动支付用户）
- **披露/更新时间**：2026-09-21
- **所属子类**：`A1/A2/A6（SessionInstaller 绕过受限设置 + AI 驱动无障碍 + Go Agent + FRP 内网穿透持久化）`（Android）
- **§0 准入自检**：通过（具备明确 App/界面诱骗或端侧授权边界突破环节、完整四阶段交互链及端侧四层检测落地）

## 1. 机制与诱骗面综述

SecurityWeek 于 2026 年 9 月 21 日深度解析了 Zimperium 披露的 AI 自动化木马 RatHat 的三层工程架构与受限设置绕过链：其一阶段 Dropper 内置两个加密资产，调用 Android 原生 `SessionInstaller` 会话式安装 API 绕过 Android 13–16 受限设置（Restricted Settings）；落地后的完整木马拆分为三大模块——负责诱导用户界面与获取核心系统权限的 Android 主应用、通过无线 ADB 提权后独立运行的 Go 原生系统代理（Go Agent），以及用于维持穿透防火墙持久远控信道的 FRP（Fast Reverse Proxy）客户端。

## 2. 端侧四阶段交互链

1. 【阶段1·加密双资产 Dropper 借 SessionInstaller 绕过受限设置】一阶段 Dropper 携带两份加密载荷落地，利用原生 `SessionInstaller` API 模拟商店安装流部署主应用，绕过受限设置对无障碍开关的灰显拦截。
2. 【阶段2·Android 主应用界面诱导获取无障碍与系统权限】主应用负责前台交互伪装与权限引导，驱动受害者授予无障碍服务等关键系统权限。
3. 【阶段3·生成式 AI 动态自动化与无线 ADB 释放 Go 原生代理】结合实时 AI 决策操控无障碍树自动完成无线 ADB 自配对，在应用沙箱外释放并运行 Go 编写的原生高权代理。
4. 【阶段4·FRP 反向代理持久化维持全天候设备接管】同时部署 FRP 客户端建立稳定反向隧道，即便用户卸载前端恶意 App，原生 Go Agent 与 FRP 隧道仍可维持隐蔽控制。

## 3. 核心要点提炼

- 完整揭示了 RatHat“Dropper（`SessionInstaller` 破受限设置）+ Android 主 App（UI 诱导）+ Go Native Agent（沙箱外执行）+ FRP Client（反向穿透持久远控）”的四段式工业级架构。
- 将原生 Go 进程与 FRP 隧道剥离到 Android 应用层之外，使常规“在系统设置中卸载恶意 App”无法彻底清除木马。
- 端侧处置必须结合 ADB 无线调试配对设备清单清理与 `/data/local/tmp` 异常原生 Go/FRP 进程查杀。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态/安装前置风控）**：拦截非官方商店来源包体调用 `SessionInstaller` 解密释放 `assets` 内嵌双加密载荷的行为，并静态检测内嵌 Go/FRP ARM64 ELF 二进制的 APK。
- **HSDR（端侧运行时行为审计）**：监控无障碍服务触发无线 ADB 自配对后在 `/data/local/tmp` 等可执行路径释放并运行独立 Go 原生代理与 FRP 反向隧道进程的高危链路。
- **page-tagger（界面与话术语义识别）**：对 Dropper 引导点击“立即更新/修复组件”触发本地二次安装的界面以及随后的无障碍强压提示页进行高危打标。
- **3B Agent（端侧交互拦截与实时提示）**：3B Agent 在检测到侧载包借 `SessionInstaller` 拉起二阶段并试图开启无线调试时，即时拦截并引导用户检查“开发者选项 → 无线调试 → 已配对设备”清除恶意配对。

## 5. 一手验证来源

- [SecurityWeek — RatHat Android Trojan Uses AI for Automation (SessionInstaller, Go Agent & FRP)](https://www.securityweek.com/rathat-android-trojan-uses-ai-for-automation/)（收录日期：2026-12-08）
