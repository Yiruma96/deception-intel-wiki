# [事件] Apple官方ScheduleOSUpdateCommand指令规范（macOS 26.0迁移至DDM）：InstallForceRestart与延迟耗尽强制锁屏输密更新机理

- **追踪批次**：`Hop-155B`
- **涉及地区**：全球
- **披露/更新时间**：2026-06
- **§0 准入自检**：Apple开发者官方文档ScheduleOSUpdateCommand（标注macOS 10.11–26.0并迁移至DDM）详述InstallASAP、InstallForceRestart与InstallLater延迟上限机制（耗尽后每次回主屏强弹输密更新直至不可用），对照出企业原生强制更新与黑产假系统更新勒索弹窗的差异。

## 1. 机制与诱骗面综述

综合Apple Developer官方《Schedule OS Update》与《ScheduleOSUpdateCommand.Command.UpdatesItem》：该经典MDM系统更新调度指令（现于macOS 26.0 / iOS 26.0起全面由声明式软件更新接棒）支持NotifyOnly、DownloadOnly、InstallASAP、InstallForceRestart与InstallLater等策略；在延迟次数耗尽后，系统会在用户每次返回主屏时强制弹出原生锁屏密码授权更新提示直至批准，使设备在完成更新前几乎无法正常使用。了解该原生强制交互有助于端侧精准区分“受监管企业设备的原生系统更新强提示”与“个人非受管Mac/iPhone上第三方网页/App伪造的锁屏式假更新勒索弹窗”。

## 2. 端侧四阶段交互链

1. 正规受监管企业设备依托ScheduleOSUpdateCommand或DDM软件更新策略在系统设置原生流程中触发倒计时与强制重启更新 → 2. 鱼叉钓鱼与广告勒索团伙刻意模仿这种“延迟耗尽立即强制重启更新，否则设备不可用”的压迫感，在浏览器全屏或恶意App中渲染高仿系统升级阻塞窗 → 3. 诱导非受管个人用户点击假窗口中的“立即下载更新补丁.dmg”或输入Apple ID/开机密码解锁 → 4. 端侧page-tagger应结合设备受监管状态与窗口进程归属，秒级识破非受管设备上伪造的强制更新阻塞弹窗

## 3. 核心要点提炼

> Apple ScheduleOSUpdateCommand仅限受监管设备并在系统原生层执行更新调度（macOS 26.0起全面迁移至DDM），非受管个人机出现全屏强制更新阻塞窗即为高危伪造。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧page-tagger与HSDR应对非受管个人Mac/iOS设备中由浏览器或第三方进程渲染的“系统强制更新阻塞/不升级将停用”界面直接判定为假更新钓鱼并阻断。

## 5. 一手验证来源

- [Schedule OS Update | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/schedule-os-update-command)
- [ScheduleOSUpdateCommand.Command.UpdatesItem | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/scheduleosupdatecommand/command-data.dictionary/updatesitem)
