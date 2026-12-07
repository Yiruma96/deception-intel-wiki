---
title: "[事件] Android StrandHogg任务亲和性劫持（taskAffinity与allowTaskReparenting）零权限偷换目标银行登录页案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-10"
hop: "Hop-127A"
ui_self_check: "零权限恶意应用在清单中将自身Activity的taskAffinity伪装为目标银行包名并开启allowTaskReparenting后，每当受害者点击桌面真银行图标启动时，屏幕上悄然浮现的实为木马高仿登录页。"
---

# [事件] Android StrandHogg任务亲和性劫持（taskAffinity与allowTaskReparenting）零权限偷换目标银行登录页案

## 0. §四.4 界面诱骗一句话自检
> 零权限恶意应用在清单中将自身Activity的taskAffinity伪装为目标银行包名并开启allowTaskReparenting后，每当受害者点击桌面真银行图标启动时，屏幕上悄然浮现的实为木马高仿登录页。

## 1. 事件摘要与核心载体
Android Developers官方安全风险指南（OWASP MASVS-PLATFORM）系统梳理StrandHogg任务栈劫持（Task Affinity Vulnerability）机理与缓解方案：恶意应用无需申请任何高危权限，只需在AndroidManifest中将恶意钓鱼Activity的taskAffinity设为目标合法应用（如某主流银行App）的包名，并配合allowTaskReparenting="true"与Intent劫持；当用户正常点击目标银行图标启动应用时，Android多任务栈重归属机制会将恶意钓鱼Activity无缝置顶于真银行任务栈前方呈现，受害者误以为正在登录真银行而交出账密或批准恶意权限，官方建议将minSdkVersion升至30并禁用不安全任务重归属。

## 2. 端侧交互行为链（4 阶段）
1. 零权限恶意应用在Manifest中配置taskAffinity指向目标银行或高价值应用包名并开启allowTaskReparenting → 2. 受害者无察觉安装该恶意应用后，照常点击手机桌面的正版银行App图标 → 3. Android任务栈重归属逻辑将恶意钓鱼Activity无缝插队并置顶于正版银行任务栈最前方 → 4. 受害者误信已打开真银行App并输入登录凭据或授权弹窗，完成零权限无缝界面劫持

## 3. 权威披露核心信号与界面诱骗机制
> StrandHogg通过操纵taskAffinity与allowTaskReparenting在零权限下将恶意钓鱼页无缝置顶于正版应用任务栈上方，令受害者点击官方图标即落入假登录页。

## 4. 3B Agent 端侧防御与检测要点
端侧SG静态扫描直接拦截第三方APK声明指向其他已安装金融/政务应用包名的taskAffinity配置，并由HSDR阻断跨包任务栈异常重归属置顶。

## 5. 权威一手信源
- [StrandHogg Attack / Task Affinity Vulnerability - Android Developers](https://developer.android.com/privacy-and-security/risks/strandhogg)
