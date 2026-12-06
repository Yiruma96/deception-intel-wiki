---
title: "[事件] Ducktail与Rhadamanthys假冒社媒广告版权侵权封停诱导解压双击伪装文档劫持商业账户案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-11"
hop: "Hop-73B"
ui_self_check: "企业数字营销人员在商务社交私信或邮箱及本地解压文件夹界面中，被企业广告主页涉嫌知识产权侵权将在24小时内封停请核对申诉材料的话术恐吓，输入密码解压并双击顶着PDF或图片图标的木马程序。"
---

# [事件] Ducktail与Rhadamanthys假冒社媒广告版权侵权封停诱导解压双击伪装文档劫持商业账户案

## 0. §四.4 界面诱骗一句话自检
> 企业数字营销人员在商务社交私信或邮箱及本地解压文件夹界面中，被企业广告主页涉嫌知识产权侵权将在24小时内封停请核对申诉材料的话术恐吓，输入密码解压并双击顶着PDF或图片图标的木马程序。

## 1. 事件摘要与核心载体
Check Point与WithSecure披露针对Meta Business企业广告账户的定向社工木马行动：攻击者群发版权侵权限时封停警告，诱导营销专员从云盘下载输入口令解压证据包并双击伪装文档图标的加载器，盗刷企业广告额度。

## 2. 端侧交互行为链（4 阶段）
1. 定向锁定企业社媒投放负责人发送知识产权侵权限时24小时封号警告 → 2. 附带云盘链接与解压密码诱导下载所谓侵权截图证据与申诉表压缩包 → 3. 营销人员手动输密解压并在目录内双击伪装PDF文档图标的可执行程序 → 4. 窃取已登录浏览器Cookie绕过双因素认证接管企业商务广告账户盗刷

## 3. 权威披露原话与界面诱骗信号
> The malware is designed to steal browser cookies and take advantage of authenticated Facebook sessions to steal information from the victim's Facebook account and ultimately hijack any Facebook Business account

## 4. 3B Agent 端侧防御与检测要点
对加密压缩包解压目录内伪装文档图标的可执行程序与快捷方式执行端侧图标与文件头强校验阻断。

## 5. 权威一手信源
- [CopyRh(ight)adamantys Campaign: Rhadamanthys Exploits IP Infringement Baits - Check Point Research](https://research.checkpoint.com/2024/massive-phishing-campaign-deploys-latest-rhadamanthys-version/)
- [DUCKTAIL: An infostealer malware targeting Facebook Business accounts - WithSecure](https://www.withsecure.com/en/resources-hub/w-labs/ducktail/)
