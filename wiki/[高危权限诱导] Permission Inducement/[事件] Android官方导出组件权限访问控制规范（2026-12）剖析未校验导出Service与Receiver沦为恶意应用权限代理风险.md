---
title: "[事件] Android官方导出组件权限访问控制规范（2026-12）剖析未校验导出Service与Receiver沦为恶意应用权限代理风险"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-127A"
ui_self_check: "当机内已获通讯录、短信或定位权限的合法应用导出了未绑定android:permission且未调用enforceCallingPermission的Service/Receiver时，零权限恶意应用可直接调用该导出组件将其作为“权限代理”窃取敏感数据。"
---

# [事件] Android官方导出组件权限访问控制规范（2026-12）剖析未校验导出Service与Receiver沦为恶意应用权限代理风险

## 0. §四.4 界面诱骗一句话自检
> 当机内已获通讯录、短信或定位权限的合法应用导出了未绑定android:permission且未调用enforceCallingPermission的Service/Receiver时，零权限恶意应用可直接调用该导出组件将其作为“权限代理”窃取敏感数据。

## 1. 事件摘要与核心载体
Android Developers于2026年12月1日更新的官方安全规范《对导出的组件的基于权限的访问控制》（OWASP MASVS-PLATFORM）系统剖析跨应用“权限代理（Permission Proxying）”漏洞成因：若某合法应用组件同时满足已导出（android:exported="true"）、执行需敏感权限的任务（如READ_CONTACTS）、清单未声明android:permission且代码未执行enforceCallingPermission调用方校验四大条件，零权限恶意应用即可在无任何用户授权弹窗下直接绑定或调用该组件，借合法应用身份代为执行敏感数据读取或高危操作。

## 2. 端侧交互行为链（4 阶段）
1. 零权限恶意应用落地Android终端，避免直接向用户弹出通讯录/短信/位置高危授权请求 → 2. 枚举机内已获高危权限的合法应用，定位未受权限校验保护的导出Service、Receiver或ContentProvider → 3. 通过隐式或显式Intent跨进程调用该漏洞导出组件，将其作为“权限代理” → 4. 借合法应用已持有的系统权限零弹窗完成通讯录读取或敏感操作执行

## 3. 权威披露核心信号与界面诱骗机制
> 未绑定清单权限且缺失enforceCallingPermission校验的导出组件可被零权限恶意应用直接滥用为“权限代理”，绕过运行时权限弹窗执行敏感操作。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在静态图谱扫描中标记机内高危应用的未受保护导出组件，由HSDR对未知低权应用跨进程频繁调用合法应用敏感导出Service/Provider的代理越权链实施拦截。

## 5. 权威一手信源
- [Permission-based Access Control to Exported Components - Android Developers](https://developer.android.com/privacy-and-security/risks/access-control-to-exported-components?hl=zh-cn)
