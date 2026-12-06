---
title: "[事件] 假冒Google Business Profile商家主页违规停用通知诱导中小店主在克隆表单输入凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2026-05"
hop: "Hop-73B"
ui_self_check: "中小商户店主在手机或电脑打开的仿冒Google商家资料核验页面中，被商家主页因版权或违规举报将在24小时内从地图搜索下架的紧急通知恐吓，在克隆登录框中连续填入Google账号密码与两步验证码。"
---

# [事件] 假冒Google Business Profile商家主页违规停用通知诱导中小店主在克隆表单输入凭据案

## 0. §四.4 界面诱骗一句话自检
> 中小商户店主在手机或电脑打开的仿冒Google商家资料核验页面中，被商家主页因版权或违规举报将在24小时内从地图搜索下架的紧急通知恐吓，在克隆登录框中连续填入Google账号密码与两步验证码。

## 1. 事件摘要与核心载体
Bitdefender于2026年5月披露针对本地商户的Google Business Profile钓鱼激增：诈骗者伪造“店铺被举报将在24小时内停用隐藏”消息或恶意所有权转移请求，诱导依赖地图客流的店主在手机端窄屏克隆登录页交出账号密码与2FA验证码。

## 2. 端侧交互行为链（4 阶段）
1. 冒充Google商家支持团队发送店铺因违规举报将于24小时内停用的紧急通知 → 2. 焦虑店主在手机端点击立即验证链接难以辨识隐藏的仿冒域名 → 3. 页面渲染逼真的克隆Google登录与二次验证码核验表单 → 4. 攻击者实时劫持账号篡改地图门店电话导流客户或向店主勒索赎金

## 3. 权威披露原话与界面诱骗信号
> Scammers increasingly send fake messages pretending to come from Google Business Profile support, verification teams, or even customers. These messages are often designed to steal login credentials, verification codes, or access to your account.

## 4. 3B Agent 端侧防御与检测要点
商户主账号应启用绑定域名的通行密钥，端侧移动端浏览器对声称商家主页停用并索要密码与验证码的外部域名标红阻断。

## 5. 权威一手信源
- [Got a message on Google Business? It could be a scam - Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/google-business-profile-phishing-scams)
