---
title: "[事件] Android本地数据库与敏感数据最小化安全规范（Room与SQLite防注入）：防暴露敏感凭据被越权组件与恶意插件窃取"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-09"
hop: "Hop-151A"
ui_self_check: "Android官方SQL注入与本地数据保护风险规范要求采用Room编译期参数化校验、强加盐哈希与AES-256加密并最小化第三方敏感接口暴露，防范已遭诱权或同机恶意应用借暴露ContentProvider注入窃取本地凭据库。"
---

# [事件] Android本地数据库与敏感数据最小化安全规范（Room与SQLite防注入）：防暴露敏感凭据被越权组件与恶意插件窃取

## 0. §四.4 界面诱骗一句话自检
> Android官方SQL注入与本地数据保护风险规范要求采用Room编译期参数化校验、强加盐哈希与AES-256加密并最小化第三方敏感接口暴露，防范已遭诱权或同机恶意应用借暴露ContentProvider注入窃取本地凭据库。

## 1. 事件摘要与核心载体
Android Developers官方《SQL injection | Security》围绕本地SQLite与ContentProvider数据暴露风险提出系统加固要求：推荐使用Room持久化库实现编译期SQL参数校验以杜绝拼接注入，对凭据实施强单向加盐哈希与256位AES商业级加密，并严格最小化第三方应用访问敏感数据接口的权限面。在端侧复合攻击场景中，当受害者手机已被诱骗安装恶意应用时，若同机金融或办公App存在未鉴权导出ContentProvider叠加SQL注入缺陷，恶意软件甚至无需无障碍或Root权限即可直接借ContentResolver跨应用拖库窃取敏感会话与个人资料。

## 2. 端侧交互行为链（4 阶段）
1. 受害者手机被诱导侧载安装了表面仅申请极少权限的轻量窃密App（绕过传统高危权限静态告警） → 2. 恶意应用扫描本机已安装的金融、社交或企业App，探测是否存在未加权保护的导出ContentProvider与SQL拼接缺陷 → 3. 通过构造恶意projection/selection参数发起跨应用SQL注入，静默拖取目标应用本地SQLite数据库中的明文Token与个人隐私 → 4. 端侧SG应将应用静默扫描其他包ContentProvider并发送异常SQL语法查询的行为纳入跨应用越权窃密检测

## 3. 权威披露核心信号与界面诱骗机制
> Android本地数据安全规范强调Room参数化校验、AES-256加密与最小化第三方接口暴露，防范轻量侧载木马借跨应用SQL注入无感拖库。

## 4. 3B Agent 端侧防御与检测要点
应用开发侧应以Room替代原始SQL拼接并禁止敏感ContentProvider无鉴权导出；端侧HSDR需监控未知应用跨包调用陌生ContentProvider的异常查询。

## 5. 权威一手信源
- [SQL injection | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/sql-injection)
