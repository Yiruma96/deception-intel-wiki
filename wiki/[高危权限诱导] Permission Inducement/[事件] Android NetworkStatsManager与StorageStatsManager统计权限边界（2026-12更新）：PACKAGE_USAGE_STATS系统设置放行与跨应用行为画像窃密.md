# [事件] Android NetworkStatsManager与StorageStatsManager统计权限边界（2026-12更新）：PACKAGE_USAGE_STATS系统设置放行与跨应用行为画像窃密

- **追踪批次**：`Hop-155A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：2026年12月4日更新的Android NetworkStatsManager与StorageStatsManager API文档明确两者均依赖PACKAGE_USAGE_STATS系统级权限（须引导用户在系统设置手动开启“有权查看使用情况的应用”），揭示假清理/假省电软件诱权后对整机金融App流量与活跃规律进行跨应用画像侦察。

## 1. 机制与诱骗面综述

综合Android Developers于2026年12月4日更新的《NetworkStatsManager》与《StorageStatsManager》参考规范：两项统计API均要求持有PACKAGE_USAGE_STATS权限——系统默认不向第三方应用授予，但允许应用声明后引导用户跳转“系统设置 > 特殊应用访问 > 有权查看使用情况的应用”手动开启。除常规借UsageStatsManager监听前台网银包名触发钓鱼覆盖层外，恶意软件获此权限后还可经NetworkStatsManager/StorageStatsManager跨应用审计目标金融与社交App的网络活跃时段与数据体积变化，精准挑选受害者高活跃或刚完成网银交互的时机下发钓鱼诱导。

## 2. 端侧四阶段交互链

1. 伪装为“深度空间清理/流量监控助手”的侧载App在首屏以“需要统计各应用缓存与流量”为由，引导用户进入系统设置开启PACKAGE_USAGE_STATS（使用情况访问权） → 2. 获权后恶意应用不仅实时监听前台打开的网银与钱包包名，还通过NetworkStatsManager/StorageStatsManager精准画像用户金融与通讯App使用习惯 → 3. 当监测到目标网银或加密钱包进入前台并产生网络交互瞬间，立即触发悬浮窗覆盖或高仿真推送钓鱼 → 4. 端侧SG与HSDR需将侧载清理/流量工具诱获PACKAGE_USAGE_STATS后叠加悬浮窗或通知劫持的行为列为高危侦察覆盖链

## 3. 核心要点提炼

> NetworkStatsManager与StorageStatsManager均依赖用户手动授予PACKAGE_USAGE_STATS，被假清理与流量工具用于跨应用侦察金融App活跃时机并配合覆盖钓鱼。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应对声明PACKAGE_USAGE_STATS叠加SYSTEM_ALERT_WINDOW的侧载工具类APK触发高危银行木马预警，并限制其后台高频轮询前台包名。

## 5. 一手验证来源

- [NetworkStatsManager | API reference - Android Developers](https://developer.android.com/reference/android/app/usage/NetworkStatsManager)
- [StorageStatsManager | API reference - Android Developers](https://developer.android.com/reference/android/app/usage/StorageStatsManager)
