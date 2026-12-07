---
title: "[事件] Android官方OWASP MASVS应用安全风险全景目录（2026-11更新）系统映射StrandHogg、Tapjacking、动态加载与跨包权限交互基线"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-136A"
ui_self_check: "Google于2026年11月更新的Android官方OWASP MASVS风险总目录系统划分MASVS-PLATFORM、MASVS-STORAGE与MASVS-CODE三大交互/权限面，为端侧SG静态规则库提供权威分类锚点。"
---

# [事件] Android官方OWASP MASVS应用安全风险全景目录（2026-11更新）系统映射StrandHogg、Tapjacking、动态加载与跨包权限交互基线

## 0. §四.4 界面诱骗一句话自检
> Google于2026年11月更新的Android官方OWASP MASVS风险总目录系统划分MASVS-PLATFORM、MASVS-STORAGE与MASVS-CODE三大交互/权限面，为端侧SG静态规则库提供权威分类锚点。

## 1. 事件摘要与核心载体
Android Developers于2026年11月16日更新《Mitigate security risks in your app》全景索引，依据OWASP MASVS控制项将Android端侧高危权限与跨组件诱骗风险系统归类：MASVS-PLATFORM覆盖StrandHogg任务亲和性劫持、Tapjacking点按劫持、Implicit Intent劫持、PendingIntent、Intent Redirection、Sticky Broadcasts、WebView原生桥与android:exported/debuggable；MASVS-STORAGE覆盖FileProvider目录暴露、外部存储敏感数据、WebView不安全文件包含与ZipSlip；MASVS-CODE覆盖Custom Permissions、createPackageContext、Dynamic Code Loading与Secure Clipboard Handling，构成端侧静态审计（SG）与行为识别（HSDR）的官方权威对照字典。

## 2. 端侧交互行为链（4 阶段）
1. 端侧恶意应用与漏洞利用链围绕MASVS-PLATFORM界面/组件交互面与MASVS-CODE动态加载面规避商店与用户审查 → 2. 组合StrandHogg、Tapjacking、动态代码加载（DCL）或弱自定义权限（Custom Permissions）实现零弹窗或低阻力越权 → 3. 端侧SG依据2026年11月官方MASVS全景条目建立结构化静态风险清单 → 4. 与HSDR运行时行为拦截联动封堵全链条跨应用权限诱导

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年11月官方OWASP MASVS风险目录将Tapjacking、StrandHogg、动态代码加载与跨组件权限交互统一映射为端侧审计基准。

## 4. 3B Agent 端侧防御与检测要点
端侧SG规则引擎应按MASVS-PLATFORM/STORAGE/CODE三大域对齐静态检出项，确保覆盖自定义权限抢注、createPackageContext越权与动态代码加载热更新。

## 5. 权威一手信源
- [Mitigate security risks in your app (OWASP MASVS Index) - Android Developers](https://developer.android.com/privacy-and-security/risks)
