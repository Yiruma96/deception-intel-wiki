---
title: "[事件] Android官方Intent Redirection规范（2026-10更新）揭示嵌套Intent重定向滥用URI权限标志访问非导出私有组件链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-136A"
ui_self_check: "当高权应用将外部Intent Extras中嵌套的序列化Intent直接用于拉起新组件且未清除FLAG_GRANT_READ_URI_PERMISSION等标志时，零权限攻击者即可借Intent重定向访问目标非导出ContentProvider与私有功能。"
---

# [事件] Android官方Intent Redirection规范（2026-10更新）揭示嵌套Intent重定向滥用URI权限标志访问非导出私有组件链

## 0. §四.4 界面诱骗一句话自检
> 当高权应用将外部Intent Extras中嵌套的序列化Intent直接用于拉起新组件且未清除FLAG_GRANT_READ_URI_PERMISSION等标志时，零权限攻击者即可借Intent重定向访问目标非导出ContentProvider与私有功能。

## 1. 事件摘要与核心载体
Android Developers官方安全风险规范《Intent redirection》（2026年10月更新，归属OWASP MASVS-PLATFORM）详述了嵌套Intent重定向引发的跨边界权限代理缺陷：当受害应用从外部Intent的extras字段提取并直接转发嵌套Intent时，攻击者可完全或部分控制目标组件与参数，借受害应用的特权上下文触发内部未公开功能，或携带FLAG_GRANT_READ_URI_PERMISSION / FLAG_GRANT_WRITE_URI_PERMISSION标志越权读写非导出（unexported）ContentProvider私有数据；官方建议优先采用不可变PendingIntent或使用IntentSanitizer与resolveActivity白名单严格校验包名与类名。

## 2. 端侧交互行为链（4 阶段）
1. 零敏感权限恶意应用落地Android终端并定位本机存在嵌套Intent转发逻辑的高信任应用 → 2. 构造包含指向目标非导出ContentProvider或敏感内部Activity的嵌套Intent并附加URI授权标志 → 3. 通过外部Intent投递至受害应用触发Intent Redirection → 4. 在不向用户弹出任何新权限申请窗的情况下借受害应用身份读写私有数据或执行敏感动作

## 3. 权威披露核心信号与界面诱骗机制
> Android官方规范指出Intent Redirection可令攻击者借受害应用上下文执行内部特权功能或携带URI权限标志越权访问非导出ContentProvider。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在静态审计阶段检出直接从getParcelableExtra提取Intent并传入startActivity/startService且未清除URI授权标志或未走IntentSanitizer校验的高危组件。

## 5. 权威一手信源
- [Intent redirection | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/intent-redirection)
