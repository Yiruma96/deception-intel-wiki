---
title: "[事件] Android官方createPackageContext与跨应用脚本注入（Cross-App Scripting）规范（2026-10更新）封堵借高权宿主动态加载越权链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-137A"
ui_self_check: "Android官方MASVS-CODE规范警示错误调用createPackageContext加载外部包代码或存在跨应用脚本注入（Cross-App Scripting）缺陷，均可令零权限恶意应用在受信任高权宿主上下文中直接执行任意逻辑。"
---

# [事件] Android官方createPackageContext与跨应用脚本注入（Cross-App Scripting）规范（2026-10更新）封堵借高权宿主动态加载越权链

## 0. §四.4 界面诱骗一句话自检
> Android官方MASVS-CODE规范警示错误调用createPackageContext加载外部包代码或存在跨应用脚本注入（Cross-App Scripting）缺陷，均可令零权限恶意应用在受信任高权宿主上下文中直接执行任意逻辑。

## 1. 事件摘要与核心载体
综合Android Developers官方两份核心代码安全风险规范（《createPackageContext》与2026年10月更新的《Cross-app scripting》）：一方面，若高权应用调用createPackageContext并搭配CONTEXT_INCLUDE_CODE加载外部不可信包名上下文，零权限恶意应用只需抢注或伪装目标包名即可将自身代码注入宿主进程直接继承其全部敏感权限；另一方面，跨应用脚本注入（Cross-App Scripting）允许恶意应用借Intent向受害应用的WebView注入未净化脚本，在宿主已登录会话与权限上下文中窃取Cookie与凭据。

## 2. 端侧交互行为链（4 阶段）
1. 零权限恶意应用落地Android终端，探测本机常用高权App是否调用createPackageContext或暴露未净化WebView Intent入口 → 2. 伪装目标外部包名等待宿主加载，或通过Intent向目标WebView传入恶意脚本参数（Cross-App Scripting） → 3. 恶意代码在受害高权App进程与权限上下文中无弹窗直接执行 → 4. 免新增系统权限申请即窃取宿主会话令牌与敏感用户数据

## 3. 权威披露核心信号与界面诱骗机制
> Android官方规范明确不安全使用createPackageContext与Cross-App Scripting均可令外部低权应用借壳在受信任宿主上下文中越权执行代码。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在静态审计阶段拦截对非同签名包调用createPackageContext(..., CONTEXT_INCLUDE_CODE)的高危模式，并对导出Activity直接将Intent Extra传入WebView的行为标红。

## 5. 权威一手信源
- [createPackageContext | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/create-package-context)
- [Cross-app scripting | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/cross-app-scripting)
