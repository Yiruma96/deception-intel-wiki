# [事件] Apple官方Service Management（SMAppService）与PKG安装器迁移规范：macOS 13+登录项与LaunchAgent后台任务透明化治理

- **追踪批次**：`Hop-157B`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：Apple开发者官方文档SMAppService与PKG安装器迁移指南明确macOS 13+通过SMAppService.agent(plistName:)统一纳管登录项与内嵌LaunchAgent并接入“系统设置 > 通用 > 登录项”（BTM）透明化审计，直接揭示假安装器诱导用户手动允许“未知开发者后台项”的持久化诱骗路径。

## 1. 机制与诱骗面综述

综合Apple Developer官方《SMAppService》与《Updating your app package installer to use the new Service Management API》规范：自macOS 13 Ventura起，Apple要求应用与PKG安装器放弃散落写入`/Library/LaunchAgents`或`/Library/LaunchDaemons`的传统隐蔽持久化方式，转而将辅助可执行文件内嵌于应用包并通过`SMAppService.agent(plistName:)`或`SMAppService.daemon(plistName:)`注册，系统会在“系统设置 > 通用 > 登录项与扩展（Background Task Management, BTM）”中向用户弹出明确通知并允许随时关闭（开发测试阶段可通过`sudo sfltool resetbtm`重置BTM状态）。面对BTM透明化防线，在野macOS窃密木马（如AMOS、Poseidon变种）与假PKG安装器在安装步骤中专门设计图文引导页，以“为确保驱动/插件正常运行，请在右上角弹出的‘已添加后台项目’提示中点击允许，切勿在登录项中关闭未知开发者进程”的话术诱导用户主动放行恶意持久化守护进程。

## 2. 端侧四阶段交互链

1. 受害者运行伪装为生产力插件、VPN客户端或破解工具的macOS假PKG/DMG安装器，安装器向系统注册内嵌或外置LaunchAgent持久化项 → 2. macOS 13+ BTM机制立即在屏幕右上角弹出系统通知“已添加可在后台运行的项目（来自未识别的开发者）” → 3. 假安装器同步在前景弹出高亮图文提示框，谎称“系统误报为未知开发者，请在登录项中保持开启否则软件将闪退失效” → 4. 受害者按诱导忽略BTM告警甚至手动切回开启开关，致使恶意后台代理在每次重启后持续窃取浏览器Cookie、钥匙串与加密货币钱包

## 3. 核心要点提炼

> macOS 13+ `SMAppService`与BTM机制将后台持久化全面显性化，迫使攻击者在假安装器中叠加“请放行未知开发者后台项目”的UI诱导话术，成为M2/M3类诱骗的显著检测锚点。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应监控BTM启动项新增事件并与当前前台安装器窗口关联，对未公证/无有效Team ID却触发BTM注册的进程重点告警；page-tagger与3B Agent需精准识别安装器界面中教唆用户“忽略未知开发者后台通知”“在登录项中开启后台允许”的社工话术并即时阻断。

## 5. 一手验证来源

- [SMAppService | Apple Developer Documentation](https://developer.apple.com/documentation/servicemanagement/smappservice)
- [Updating your app package installer to use the new Service Management API | Apple Developer Documentation](https://developer.apple.com/documentation/servicemanagement/updating-your-app-package-installer-to-use-the-new-service-management-api)
