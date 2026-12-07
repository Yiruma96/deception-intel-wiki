---
title: "[事件] Apple Platform Security《App access to saved passwords》：ASAuthorizationPasswordProvider域关联硬核验与假登录弹窗识别基准"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-12"
hop: "Hop-144B"
ui_self_check: "Apple官方应用访问已保存密码规范明确仅当应用开发者与目标网站建立强关联验证时，才可通过ASAuthorizationPasswordProvider与SecAddSharedWebCredential请求钥匙串协助登录，划清原生安全登录与恶意仿冒密码窗的界线。"
---

# [事件] Apple Platform Security《App access to saved passwords》：ASAuthorizationPasswordProvider域关联硬核验与假登录弹窗识别基准

## 0. §四.4 界面诱骗一句话自检
> Apple官方应用访问已保存密码规范明确仅当应用开发者与目标网站建立强关联验证时，才可通过ASAuthorizationPasswordProvider与SecAddSharedWebCredential请求钥匙串协助登录，划清原生安全登录与恶意仿冒密码窗的界线。

## 1. 事件摘要与核心载体
Apple官方《App access to saved passwords》详细规定了macOS与iOS应用调用系统已保存密码的安全协议：合法应用须通过ASAuthorizationPasswordProvider与SecAddSharedWebCredential发起请求（可与Sign in with Apple统一编排），且仅在应用开发者与对应网站完成强域关联校验后，系统才允许在用户确认下向应用填充对应站点的保存密码。恶意macOS应用既无法通过域关联冒充银行/云盘站点调取系统已保存凭据，便转而渲染高仿“Apple ID / iCloud / 企业邮箱登录过期”自绘弹窗，诱骗受害者手动键入明文账号密码。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼或窃密应用因无法通过合法网站的域关联校验，无法调用ASAuthorizationPasswordProvider读取用户在钥匙串中保存的网银或Apple Account密码 → 2. 恶意程序在界面中弹出高仿系统或主流云服务的“会话已过期，请重新输入密码”登录窗，刻意不支持系统Password AutoFill自动填充 → 3. 受害者被迫手动输入明文账号与密码，凭据被恶意应用直接捕获回传C2 → 4. 端侧防线可通过检测“宣称Apple/云盘/银行登录却未关联对应签名团队且无合法域绑定”的输入窗识破假密码框钓鱼

## 3. 权威披露核心信号与界面诱骗机制
> Apple限定仅完成应用与网站强关联验证的程序可经ASAuthorizationPasswordProvider请求填充已保存密码，成为识破第三方仿冒登录窗的关键基准。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger与HSDR应对自称Apple Account、iCloud或主流金融/办公登录页却归属未知签名进程、且缺失合法域关联的密码输入框触发高危钓鱼阻断。

## 5. 权威一手信源
- [App access to saved passwords - Apple Support](https://support.apple.com/guide/security/app-access-to-saved-passwords-sec8762eb992/web)
