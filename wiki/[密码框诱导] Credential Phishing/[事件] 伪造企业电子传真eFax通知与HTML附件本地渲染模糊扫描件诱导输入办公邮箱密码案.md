---
title: "[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "北美 / 全球"
date: "2024-11"
hop: "Hop-73B"
ui_self_check: "受害者在本地浏览器打开的仿冒企业eFax电子传真HTML附件预览界面中，被模糊处理的传真扫描缩略图与请登录企业邮箱解锁完整机密传真件弹窗误导，在预填本人邮箱的伪造密码框中输入办公口令。"
---

# [事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在本地浏览器打开的仿冒企业eFax电子传真HTML附件预览界面中，被模糊处理的传真扫描缩略图与请登录企业邮箱解锁完整机密传真件弹窗误导，在预填本人邮箱的伪造密码框中输入办公口令。

## 1. 事件摘要与核心载体
Proofpoint与Cofense披露高频针对高校与企业财务法务的电子传真钓鱼：攻击者发送高仿eFax新传真到达邮件及HTML附件，本地双击打开后渲染带页数元数据的模糊文档背景并弹出预填收件人邮箱的Microsoft登录遮罩窃取密码。

## 2. 端侧交互行为链（4 阶段）
1. 伪造加急商业合同或高校财务eFax电子传真通知诱导点开本地HTML附件 → 2. 浏览器本地渲染模糊传真扫描缩略图背景并叠加高仿微软办公登录框 → 3. 脚本自动预填受害者企业邮箱账号营造已识别组织身份的可信假象 → 4. 员工输入真实办公密码提交后凭据直传黑客服务器并重定向至正常文档

## 3. 权威披露原话与界面诱骗信号
> the attacker created a highly stylized message that looked like an eFax notification, which was delivered from a third-party sender

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应重点拦截带有外部来源标记的本地协议HTML文件渲染云办公登录密码框的行为。

## 5. 权威一手信源
- [Preventing Vendor Email Compromise and Advanced Phishing (eFax Lures) - Proofpoint](https://www.proofpoint.com/us/blog/email-and-cloud-threats/preventing-vendor-email-compromise-advanced-phishing)
- [Phishing Attack Targets Microsoft Users Via HTML Attachment - Cofense](https://cofense.com/blog/phishing-attack-targets-microsoft-users-via-html-attachment)
