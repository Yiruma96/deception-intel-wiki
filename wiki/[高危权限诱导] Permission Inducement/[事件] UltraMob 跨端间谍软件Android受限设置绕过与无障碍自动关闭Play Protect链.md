# UltraMob 跨端间谍软件 Android 受限设置绕过与无障碍自动关闭 Play Protect 链

- **追踪批次**：`Hop 214A`（v8.4.0）
- **涉及地区**：意大利及欧洲（Android 与 iOS 用户）
- **披露/更新时间**：2026-12-04
- **所属子类**：`A1/A2/A4（Dropper 绕过受限设置 + 假 SIM 验证无障碍自授全权限 + 自动关闭 Play Protect）`（Android）
- **§0 准入自检**：通过（具备明确 App/界面诱骗或端侧授权边界突破环节、完整四阶段交互链及端侧四层检测落地）

## 1. 机制与诱骗面综述

意大利数字权利组织 Osservatorio Nessuno 于 2026 年 11 月 30 日披露（piyolog 于 12 月 4 日整理）的跨端商业间谍软件 UltraMob，同时面向意大利 Android 与 iOS 用户分发（iOS 端甚至曾上架 App Store）。其 Android 端采用四阶段完整诱骗链：一阶段 Dropper 通过“安装验证应用”按钮部署二阶段组件 Smart Scan，借 Dropper 会话安装直接绕过 Google 受限设置（Restricted Settings）；二阶段以“SIM 卡激活验证”话术骗取无障碍服务权限，随即自动操控权限弹窗依次自授通知读取、未知来源安装、忽略电池优化、多厂商后台自启动与全盘文件访问，并**静默关闭 Google Play Protect**，同时自动授予通讯录、短信、通话记录、定位、存储、相机与麦克风全量运行时权限。

## 2. 端侧四阶段交互链

1. 【阶段1·Dropper 绕过受限设置安装二阶段】受害者安装一阶段伪装 Dropper 后，被引导点击“安装验证应用（Smart Scan）”按钮；借由 Dropper 拉起二阶段安装成功绕过 Android 13+ 受限设置（Restricted Settings）。
2. 【阶段2·仿冒 SIM 激活验证骗取无障碍】二阶段 Smart Scan 启动后弹出“SIM 卡有效性/激活验证”诱导界面，说服受害者在系统设置中为其开启无障碍服务（Accessibility Service）。
3. 【阶段3·无障碍全自动点击自授高危权限并关闭 Play Protect】获得无障碍控制权后，木马全自动操作权限对话框，依次开启通知监听、未知来源应用安装、电池优化白名单、多厂商定制 ROM 后台自启动与全文件访问权限，并导航至商店设置静默关闭 Google Play Protect。
4. 【阶段4·全量隐私权限收割与持续监听】自动批量点击允许通讯录、短信、通话记录、位置、存储、相机与麦克风运行时权限，对目标设备实施全维度持久化监控。

## 3. 核心要点提炼

- 完整覆盖“Dropper 绕过受限设置 → 假 SIM 验证诱导无障碍 → 自动点击自授 10+ 项高危权限 → 自动关闭 Play Protect”的教科书级 Android L4 自动化提权链。
- 针对多品牌 Android 厂商定制后台管理界面内置自动化点击逻辑，确保在国产与国际主流机型上均能持久化存活。
- 与同期 iOS 端潜伏 App Store 形成跨双端协同分发态势，说明商业间谍软件正系统性利用端侧 UI 自动化绕过平台商店与系统防护。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态/安装前置风控）**：对非商店来源 Dropper 经会话安装释放二阶段 APK 的父子链路强制继承受限设置拦截；对含“SIM 验证/安全扫描”字样并索要无障碍服务的侧载包实施前置预警。
- **HSDR（端侧运行时行为审计）**：监测第三方无障碍服务在获权后 120 秒内连续自动点击授予通知监听、全盘文件访问、多厂商自启动白名单或跳转至 Google Play Protect 开关页面的异常链条并立即熔断。
- **page-tagger（界面与话术语义识别）**：对“点击安装验证应用 Smart Scan”“完成 SIM 卡激活验证需开启辅助功能”等运营商/安全校验仿冒引导页进行高危打标。
- **3B Agent（端侧交互拦截与实时提示）**：3B Agent 在检测到新授权的无障碍应用试图自动打开 Play Protect 设置页或连续自点权限确认框时，立即挂起手势注入并弹窗提示“该应用正在尝试自动关闭系统安全保护”。

## 5. 一手验证来源

- [piyolog / Osservatorio Nessuno — UltraMob Android & iOS Spyware Multi-Stage Chain](https://piyolog.hatenadiary.jp/entry/2026/12/04/172241)（收录日期：2026-12-08）
