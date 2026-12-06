---
title: "[事件] Avast剖析AVITO-MMS与KupiVip安卓银行木马：点取消即死循环重弹设备管理员与默认短信管理器双强迫逼签链案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "俄罗斯与东欧"
date: "2016-05"
hop: "Hop-112A"
ui_self_check: "伪装分类信息或彩信中心应用首启即隐藏图标，随即由后台定时器启动无休止弹窗轰炸——即使反复点击“取消（Cancel）”，系统设备管理员激活框仍瞬间重弹直至用户屈服，获权后再对“设为默认短信管理器”重复同样死循环逼签。"
---

# [事件] Avast剖析AVITO-MMS与KupiVip安卓银行木马：点取消即死循环重弹设备管理员与默认短信管理器双强迫逼签链案

## 0. §四.4 界面诱骗一句话自检
> 伪装分类信息或彩信中心应用首启即隐藏图标，随即由后台定时器启动无休止弹窗轰炸——即使反复点击“取消（Cancel）”，系统设备管理员激活框仍瞬间重弹直至用户屈服，获权后再对“设为默认短信管理器”重复同样死循环逼签。

## 1. 事件摘要与核心载体
SecurityWeek 援引 Avast 安全研究团队的逆向分析，详细记录了一类采用**“无限循环拒绝无效（Continuous Loop Until Surrender）”**极端心理施压交互范式的安卓银行木马（伪装为 `AVITO-MMS`、`KupiVip`、`MMS Центр` 等本地高频生活与彩信应用）。该木马安装首次运行后先隐藏桌面启动图标并校验是否处于模拟器环境；确认处于真实手机后，立刻启动后台定时器不间断拉起系统**设备管理员（Device Admin）**激活窗口——无论受害者点击多少次 `Cancel` 取消按钮，窗口都会立刻再次霸屏弹出，直到受害者不堪其扰被迫点击激活；令人警惕的是，一旦拿下设备管理员，木马紧接着对**默认短信管理器（Default SMS Manager）**发起完全相同的死循环弹窗轰炸，双权到手后即锁死卸载路径、远程锁屏并窃取全量短信验证码与银行卡信息。

## 2. 端侧交互行为链（4 阶段）
1. **L0 仿冒本地电商与彩信中心侧载并隐藏图标**：伪装 `AVITO-MMS` 等常见本地服务诱导安装，首次启动即隐藏桌面图标并完成反模拟器校验。
2. **L1 设备管理员死循环霸屏逼签**：后台定时器高频重拉系统 `Device Admin` 授权界面，用户点击 `Cancel` 立即重弹，直至被迫同意激活。
3. **L2 默认短信管理器（ROLE_SMS）二轮死循环接管**：获得管理员后无缝切入第二轮弹窗轰炸，逼迫受害者同意将其设为系统默认短信应用。
4. **L4 阻断卸载、远程锁机与信用卡OTP收割**：凭双高危权限彻底掌控短信通道与设备锁屏权，窃取银行卡信息与动态验证码。

## 3. 权威披露原话与界面诱骗信号
> Avast 研究揭示，这种死循环重弹机制将系统原生授权框异化为拒绝服务式心理胁迫工具——用户点取消毫无意义，唯有被迫依次交出设备管理员与默认短信权限才能暂时恢复手机操作。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测在 `onActivityResult` 收到 `RESULT_CANCELED` 后经 `Timer`/`Handler.postDelayed` 立即循环重发 `ACTION_ADD_DEVICE_ADMIN` 或 `ACTION_CHANGE_DEFAULT`（默认短信）Intent 的强迫诱导代码。
- **HSDR（高敏行为识别）**：操作系统与端侧防护对同一应用在 `60` 秒内连续拉起超过 `2` 次被用户拒绝的系统高危授权窗直接熔断限频并弹出“检测到恶意弹窗强迫索权，一键强停卸载”悬浮条。
- **3B Agent**：发现新装无图标应用触发循环弹窗逼签时自动接管提示并引导下滑通知栏直达应用管理强制清除。

## 5. 权威一手信源
- [Android Banker Trojan (AVITO-MMS / KupiVip) Continuously Loops Device Admin & Default SMS Dialogs Until Victim Gives In - SecurityWeek](https://www.securityweek.com/android-trojan-steals-credit-card-info-locks-devices-remotely/)
