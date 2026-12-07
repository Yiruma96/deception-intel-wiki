---
title: "[事件] Apple Platform Security《Sign in with Apple security》：原生一键隐私登录与钓鱼页仿造“通过Apple登录”按钮窃取真实Apple ID凭据"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-02"
hop: "Hop-148B"
ui_self_check: "Apple官方Sign in with Apple安全文档明确正规集成通过系统原生面板一键完成并仅最小化请求姓名与隐藏邮箱，直接戳穿钓鱼网页在点击假“使用Apple登录”按钮后弹出仿网页表单要求输入真实Apple Account密码与6位2FA码的凭据窃取骗局。"
---

# [事件] Apple Platform Security《Sign in with Apple security》：原生一键隐私登录与钓鱼页仿造“通过Apple登录”按钮窃取真实Apple ID凭据

## 0. §四.4 界面诱骗一句话自检
> Apple官方Sign in with Apple安全文档明确正规集成通过系统原生面板一键完成并仅最小化请求姓名与隐藏邮箱，直接戳穿钓鱼网页在点击假“使用Apple登录”按钮后弹出仿网页表单要求输入真实Apple Account密码与6位2FA码的凭据窃取骗局。

## 1. 事件摘要与核心载体
Apple官方《Sign in with Apple security》阐明了原生隐私单点登录的核心交互特征：用户通过系统托管的一键确认面板（配合Touch ID/Face ID）直接使用已有Apple Account登录第三方App或网站，无需向第三方暴露明文密码，且应用仅能有限请求姓名与中继邮箱。反观大量面向Mac与iOS用户的钓鱼站点与假投资/假求职平台，常在登录页放置高仿“Sign in with Apple”按钮，点击后既不触发macOS/iOS原生系统认证弹窗也不跳转官方appleid.apple.com，而是弹出站内自绘的Apple ID账号密码+6位双重认证码表单实施实时中间人钓鱼。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼网站或套壳恶意App在登录页嵌入高仿“通过Apple登录（Sign in with Apple）”按钮利用用户对原生一键登录的信任 → 2. 受害者点击后，页面未唤起Apple系统原生认证面板，而是渲染高仿网页弹窗要求手动输入真实Apple Account邮箱、密码与手机收到的6位2FA验证码 → 3. 受害者误信提交后，攻击者实时借窃取凭据接管其Apple Account并威胁触发Find My锁机勒索 → 4. 端侧page-tagger可通过核验“点击Sign in with Apple却弹出非原生系统窗且非官方域名表单”瞬间识破假Apple登录钓鱼

## 3. 权威披露核心信号与界面诱骗机制
> 正规Sign in with Apple依托系统原生面板一键生物认证且绝不向第三方暴露明文密码，网页自绘假Apple ID密码与2FA表单即为确定性钓鱼。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger与浏览器防线应对非apple.com官方域名的网页在点击“Sign in with Apple”后弹出Apple Account密码与6位验证码输入表单实施即时阻断。

## 5. 权威一手信源
- [Sign in with Apple security - Apple Support](https://support.apple.com/guide/security/sign-in-with-apple-security-secda721bdd7/web)
