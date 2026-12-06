---
title: "[事件] 滥用浏览器本地内存Blob URI动态渲染无外部域名办公登录框窃取企业凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2024-09"
hop: "Hop-73B"
ui_self_check: "受害者在浏览器本地内存动态生成的无外部域名高仿Microsoft 365登录界面中，被会话超时或共享账单需重新验证身份的话术欺骗，在地址栏仅显示blob前缀的伪造密码框中输入企业邮箱账号与密码。"
---

# [事件] 滥用浏览器本地内存Blob URI动态渲染无外部域名办公登录框窃取企业凭据案

## 0. §四.4 界面诱骗一句话自检
> 受害者在浏览器本地内存动态生成的无外部域名高仿Microsoft 365登录界面中，被会话超时或共享账单需重新验证身份的话术欺骗，在地址栏仅显示blob前缀的伪造密码框中输入企业邮箱账号与密码。

## 1. 事件摘要与核心载体
Trustwave SpiderLabs披露利用HTML走私与浏览器Blob URI协议的零外部落地页钓鱼：脚本在受害者浏览器本地内存中将Base64编码的HTML解码生成blob对象地址并渲染高仿微软登录框，因无真实钓鱼托管服务器页面而绕过安全网关。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼邮件通过轻量级云端跳板页面在受害者浏览器加载一段混淆脚本 → 2. 脚本在本地内存解码网页源码并生成blob本地内存对象地址 → 3. 当前窗口跳转至blob本地内存地址渲染像素级复刻的企业办公登录框 → 4. 受害者输入账号密码点击登录后数据经异步请求外传至攻击者接收端

## 3. 权威披露原话与界面诱骗信号
> the script decodes a Base64-encoded HTML string, creates a blob from the decoded HTML content, generates a URL for that blob, and then loads the HTML content in the current browser window.

## 4. 3B Agent 端侧防御与检测要点
端侧页面分类器不能仅依赖网络域名黑名单，必须直接检测blob与data协议文档树中的品牌登录框视觉克隆特征并阻断跨域凭据外发。

## 5. 权威一手信源
- [HTML Smuggling: How Blob URLs are Abused to Deliver Phishing Content - Trustwave SpiderLabs](https://www.trustwave.com/en-us/resources/blogs/spiderlabs-blog/html-smuggling-how-blob-urls-are-abused-to-deliver-phishing-content/)
