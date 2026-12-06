---
title: "[事件] Google竞价广告置顶高仿Bitwarden与1Password网页保险库窃取主密码"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球桌面与移动用户"
date: "2023-01"
ui_self_check: "受害者在点击Google搜索顶部赞助商广告跳转的高仿Bitwarden Web Vault或1Password登录界面，被1:1克隆解锁表单诱导一次性输入邮箱、主密码（Master Password）与Secret Key致全库失守。"
tags:
  - "Hop-53B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Google竞价广告置顶高仿Bitwarden与1Password网页保险库窃取主密码

## 0. §四.4 界面诱骗一句话自检
> 受害者在点击Google搜索顶部赞助商广告跳转的高仿Bitwarden Web Vault或1Password登录界面，被1:1克隆解锁表单诱导一次性输入邮箱、主密码（Master Password）与Secret Key致全库失守。

## 1. 事件摘要与核心载体
Malwarebytes 与 Bitwarden 披露针对主流密码管理器的 Google Ads 竞价钓鱼行动：购买品牌词使仿冒 HTTPS 广告排在真实官网上方，跳转至近形域名（如 `bitwardenlogin[.]com`、`my1password[.]com`）承载的克隆 Web Vault 界面，强制索要日常缓存极少重输的 `Secret Key` 与主密码，一次性解密接管用户全部网站凭据。

## 2. 端侧交互行为链（4 阶段）
1. 购买“Bitwarden/1Password”搜索竞价广告置顶在自然结果之上 → 2. 点击跳转近形域名承载的 1:1 像素级克隆 Web Vault 登录页 → 3. 表单同时索取邮箱、主密码及 1Password 专属 `Secret Key` 与动态验证码 → 4. 攻击者实时解密整个云端密码保险库并批量接管名下金融与企业账号。

## 3. 权威披露原话与界面诱骗信号
> The real difference is that phishing site will always have to ask for your secret key, because, well that's what they are after... with that they would have access to all the login credentials in your vault.

## 4. 3B Agent 端侧防御与检测要点
page-tagger 对包含“Master Password / Secret Key / Web Vault”特征的页面执行严格官方域名白名单校验（仅放行 `vault.bitwarden.com` 与 `my.1password.com`）。

## 5. 权威一手信源
- [Malwarebytes: Google Sponsored Ads Target Password Managers](https://www.malwarebytes.com/blog/threat-intel/2023/01/google-sponsored-ads-malvertising-targets-password-manager)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202302_Joker_AIArt_13Perm_ZeroA11y_AgentWeb_ForgedGoogleCert_8734e253|Android 2023-02 Joker 恶意计费/短信木马 Divergent imagination-AI Art（仅 13 权限零无障碍 + 伪造 Google Inc. 证书 + AgentWeb 实样）]]（`8734e2533ae5` · `Android` · 本地实样已落盘）
