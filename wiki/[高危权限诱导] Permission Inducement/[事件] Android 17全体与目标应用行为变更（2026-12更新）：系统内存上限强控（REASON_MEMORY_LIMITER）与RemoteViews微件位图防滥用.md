# [事件] Android 17全体与目标应用行为变更（2026-12更新）：系统内存上限强控（REASON_MEMORY_LIMITER）与RemoteViews微件位图防滥用

- **追踪批次**：`Hop-154A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：2026年12月4日更新的Android 17全体与目标应用行为变更规范引入基于设备RAM的全局应用内存硬上限（触发REASON_MEMORY_LIMITER终止）及RemoteViews桌面微件位图内存硬上限，遏制后台驻留木马与恶意桌面微件渲染超高分辨率假弹窗。

## 1. 机制与诱骗面综述

综合Android Developers于2026年12月4日更新的《行为变更：所有应用（Android 17）》与《行为变更：以Android 17为目标平台的应用》：系统为全部应用引入基于设备总RAM的确定性内存上限控制（超限终止记录为ApplicationExitInfo.REASON_MEMORY_LIMITER，且仅ADB shell am memory-limiter可调试调整），同时对经AppWidgetManager.updateAppWidget传递的RemoteViews实施严格位图内存硬上限（超限直接抛出IllegalArgumentException）。这两项约束一方面压缩了后台常驻多进程窃密/代理SDK的长期内存膨胀驻留，另一方面阻断流氓应用利用巨型高清微件在桌面伪造整屏钓鱼/病毒警报卡片。

## 2. 端侧四阶段交互链

1. 流氓清理与广告木马常在桌面放置伪装系统安全中心或银行通知的高分辨率巨型微件，或在后台常驻重型WebView/无头浏览器点击欺诈进程 → 2. Android 17通过全局内存上限（REASON_MEMORY_LIMITER）与RemoteViews位图预算硬上限强制拦截超载微件并终止异常膨胀后台进程 → 3. 攻击者被迫收窄单进程驻留内存或继续诱骗用户关闭电池优化与添加白名单 → 4. 端侧性能与安全遥测可结合ApplicationExitInfo异常高频内存受限记录识别后台暗藏无头广告/代理点击模块的灰黑产App

## 3. 核心要点提炼

> Android 17落地全局应用内存上限（REASON_MEMORY_LIMITER）与RemoteViews微件位图硬上限，遏制后台暗驻重型窃密进程与桌面伪造巨型警报微件。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR可将非媒体/非游戏类侧载应用后台异常高频触发内存上限或反复更新高仿系统警告桌面微件的行为列为恶意驻留与欺诈特征。

## 5. 一手验证来源

- [行为变更：所有应用 (Android 17) - Android Developers](https://developer.android.com/about/versions/17/behavior-changes-all?hl=zh-cn)
- [行为变更：以 Android 17 或更高版本为目标平台的应用 - Android Developers](https://developer.android.com/about/versions/17/behavior-changes-17?hl=zh-cn)
