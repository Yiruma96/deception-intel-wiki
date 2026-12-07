# [事件] Android Google Play自动保护（Automatic protection，2026-06更新）：拦截未知侧载渠道重打包分发并强制导回官方商店

- **追踪批次**：`Hop-153A`
- **涉及地区**：全球
- **披露/更新时间**：2026-06
- **§0 准入自检**：2026年6月8日更新的Google Play Integrity与自动保护规范详述Automatic protection服务可在用户从未知侧载渠道安装受保护应用时主动拦截并提示前往Google Play获取正版，直接压缩盗版与重打包金融/工具APK的侧载投毒面。

## 1. 机制与诱骗面综述

Android Developers官方《Play Integrity API & Automatic protection》（2026年6月8日更新）整合了运行时完整性验证与分发渠道保护：除Play Integrity API在关键节点校验设备与二进制真实性外，Google Play自动保护（Automatic protection）可保护金融与热门应用免遭未经授权的重打包与外部盗版站分发——当用户被钓鱼广告或聊天群诱导从未知渠道侧载受保护应用时，系统会自动拦截提示引导其前往Google Play安装官方正版。黑产为绕过该保护往往放弃直接重打包受保护大厂App，转而制作完全独立包名的“假安全插件/假会议伴侣”实施诱导。

## 2. 端侧四阶段交互链

1. 黑产试图重打包受Google Play Automatic protection保护的热门金融或工具应用并在第三方下载站投毒 → 2. 受害者侧载启动时遭Automatic protection拦截并弹出前往Google Play安装正版的提示 → 3. 黑产随之切换策略：改为分发独立新包名的假“银行安全认证插件/会议助手”，以规避大厂包名保护并继续诱导开启无障碍与录屏 → 4. 端侧防线需在保护已知大厂包名的同时，对无商店背书的新包名侧载插件强化权限链与UI仿冒语义检测

## 3. 核心要点提炼

> Google Play Automatic protection自动拦截经未知侧载渠道分发的受保护应用并导回官方商店，倒逼黑产转向新包名假插件/假助手诱导。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG与3B Agent应对假借知名银行/机构名义分发独立新包名“安全组件/认证助手”侧载APK的绕过话术建立专项拦截规则。

## 5. 一手验证来源

- [Play Integrity API & Automatic protection - Android Developers](https://developer.android.com/google/play/integrity)
