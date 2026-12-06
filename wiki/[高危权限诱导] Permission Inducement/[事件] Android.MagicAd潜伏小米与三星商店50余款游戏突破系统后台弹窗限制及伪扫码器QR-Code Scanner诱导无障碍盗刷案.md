---
title: "[事件] Android.MagicAd潜伏小米与三星商店50余款游戏突破系统后台弹窗限制及伪扫码器QR-Code Scanner诱导无障碍盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-109A"
ui_self_check: "从手机品牌自带官方商店下载的休闲小游戏在退出后仍突破厂商后台弹窗拦截强弹全屏欺诈广告，而短信链接推来的“QR-Code Scanner”扫码小工具则诱导开启无障碍权限锁死卸载入口盗刷网银。"
---

# [事件] Android.MagicAd潜伏小米与三星商店50余款游戏突破系统后台弹窗限制及伪扫码器QR-Code Scanner诱导无障碍盗刷案

## 0. §四.4 界面诱骗一句话自检
> 从手机品牌自带官方商店下载的休闲小游戏在退出后仍突破厂商后台弹窗拦截强弹全屏欺诈广告，而短信链接推来的“QR-Code Scanner”扫码小工具则诱导开启无障碍权限锁死卸载入口盗刷网银。

## 1. 事件摘要与核心载体
结合 Doctor Web 披露的 `Android.MagicAd.1` 与 Pradeo 截获的伪装二维码扫描器 `QR-Code Scanner` 两起实战案例，揭示了应用在“绕过 OEM 厂商后台界面限制”与“借日常微工具骗取无障碍接管”两端的技战术演进。`Android.MagicAd.1` 采用“打一枪换一地”的短命上架策略，先后混入小米 `GetApps` 与三星 `Galaxy Store` 逾 **`50` 款**休闲游戏与工具（每款仅存续约一个月即主动下架换壳，但已装终端持续受害），将加密 DEX 藏入资源目录的 Native `.so` 库中解密运行，并利用系统媒体播放器及厂商特定组件通道**强行突破 Android 系统及小米/三星 OEM 定制层的后台弹界面限制**投送背景全屏广告；而 `QR-Code Scanner` 则通过短信钓鱼分发，以辅助扫码识别为借口诱骗开启 `BIND_ACCESSIBILITY_SERVICE`，随即阻断卸载与恢复出厂操作并自动化执行网银盗刷。

## 2. 端侧交互行为链（4 阶段）
1. **L0 品牌官方商店短命白壳与短信扫码微工具触达**：用户在小米 `GetApps`/三星商店下载免费小游戏，或点击短信链接安装轻量级 `QR-Code Scanner`。
2. **L1 厂商定制后台弹窗绕过与无障碍诱导**：`MagicAd` 从加密 Native 库释放 DEX 并滥用系统媒体播放器服务绕过 OEM 后台拉起 Activity 限制；`QR-Code Scanner` 则在首屏诱导进入无障碍设置开启服务。
3. **L3 全屏欺诈窗口强弹与防重置锁死**：无视用户当前前台任务强行弹出全屏广告/诱导页，或凭无障碍监控设置界面自动后退阻止卸载及恢复出厂设置。
4. **L4 持续流量变现与自动化网银转账**：即使商店下架原包仍长期驻留手机弹窗，或实时回传键盘输入并自动点击网银完成盗刷交易。

## 3. 权威披露原话与界面诱骗信号
> 两起案例表明，攻击者一方面利用系统媒体播放器与厂商特定通道凿穿小米、三星等安卓定制系统的后台弹窗封锁线，另一方面用极简二维码扫描工具包装无障碍索权，使受害者一旦授权便丧失卸载与重置设备的控制权。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测资源目录内非标准加密 `.so` 内存释放 DEX 逻辑、滥用 `MediaSession`/通知通道后台拉起 Activity 的代码，以及扫码工具申请 `BIND_ACCESSIBILITY_SERVICE` 的权限越界。
- **page-tagger（页面打标）**：标记二维码扫描、手电筒、计算器等单一功能微工具引导开启无障碍服务的严重功能-权限背离界面。
- **HSDR + 3B Agent**：在定制 ROM 层收紧利用媒体播放服务绕过后台弹窗限制的旁路，并对阻止用户进入“应用卸载/恢复出厂设置”页面的无障碍回退点击立即熔断。

## 5. 权威一手信源
- [Android.MagicAd Trojan Concealed in 50+ Xiaomi GetApps & Galaxy Store Games Bypasses OS Background Display Restrictions - Dr.Web](https://news.drweb.com/show/?i=15262&lng=en)
- [Case Study QR-Code Scanner: Analysis of Phishing-Delivered Malware Exploiting Android Accessibility Services - Pradeo](https://pradeo.com/en/blog/accessibility-services-mobile-analysis-malware/)
