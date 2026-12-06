---
title: "[事件] Android 17.2引入增强防护模式APM系统级阻断可疑侧载应用滥用无障碍API反制DroidLock与Albiriox案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-03"
hop: "Hop-108A"
ui_self_check: "攻击者企图继续用假运营商门户或零售商下载页诱骗用户侧载APK并开启无障碍服务，但在开启增强防护模式（APM）的Android 17.2终端上系统直接在安装或赋权环节硬性熔断。"
---

# [事件] Android 17.2引入增强防护模式APM系统级阻断可疑侧载应用滥用无障碍API反制DroidLock与Albiriox案

## 0. §四.4 界面诱骗一句话自检
> 攻击者企图继续用假运营商门户或零售商下载页诱骗用户侧载APK并开启无障碍服务，但在开启增强防护模式（APM）的Android 17.2终端上系统直接在安装或赋权环节硬性熔断。

## 1. 事件摘要与核心载体
Malwarebytes 披露 Google 在 Android 17.2 中针对长期泛滥的无障碍权限诱导黑产推出系统级硬隔离机制：当用户开启“增强防护模式（`Advanced Protection Mode, APM`）”后，系统直接禁止特定高风险或非授信渠道应用在安装及运行阶段调用 `AccessibilityService` API。报告结合 `DroidLock`（诱导无障碍与管理员后投射假系统更新锁机勒索）及 `Albiriox`（仿冒零售商 Play 商店页诱导侧载并靠无障碍接管超 400 款金融应用）两类典型实战样本，阐明了操作系统从“仅靠受限设置灰色开关提示”向“高敏模式下直接封死安装与无障碍绑定”的防御演进。

## 2. 端侧交互行为链（4 阶段）
1. **L0 传统社工侧载诱饵触达**：黑产发送假运营商/零售优惠链接诱导下载声称需开启“辅助加速/安全校验”的侧载木马包。
2. **L1–L2 旧版拆盾话术遭遇APM硬门禁**：以往攻击者可通过图文教程教唆用户进应用信息右上角菜单解开“允许受限设置”，但在 Android 17.2 开启 `APM` 后，系统在安装校验与无障碍绑定层直接拦截。
3. **L3 覆盖层与自授权链条断路**：因无法取得 `AccessibilityService` 句柄，木马依赖的银行假登录覆盖层对位、2FA 屏幕窃读与息屏自动转账链全部失效。
4. **L4 黑产被迫转向关闭APM话术**：攻击者后续社工重点被迫前移至诱骗用户进系统安全中心手动关闭 `Advanced Protection Mode`。

## 3. 权威披露原话与界面诱骗信号
> 安全研究指出，绝大多数现代安卓银行木马本质上是包裹着犯罪意图的无障碍 API 封装器；Android 17.2 在增强防护模式下从安装与绑定源头切断非授信应用的无障碍调用权，大幅压缩了拆盾话术的操作空间。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：持续扫描侧载包是否声明 `BIND_ACCESSIBILITY_SERVICE` 并内嵌针对系统安全中心/`APM` 页面的跳转 Intent。
- **page-tagger（页面打标）**：新增识别诱导用户进入“系统安全与隐私 -> 增强防护模式（Advanced Protection）”关闭总开关的图文教程与客服话术。
- **HSDR + 3B Agent**：在通话或屏幕共享活跃期间，严禁引导用户降级或关闭 `APM` 增强防护开关。

## 5. 权威一手信源
- [Google Cracks Down on Android Apps Abusing Accessibility in Android 17.2 Advanced Protection Mode - Malwarebytes](https://www.malwarebytes.com/blog/mobile/2026/03/google-cracks-down-on-android-apps-abusing-accessibility)
