---
title: "[事件] 冒充税务与商业机构发送ShareFile加密财务文件通知诱导员工在克隆邮箱登录页泄密案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "美国与澳大利亚"
date: "2023-02"
hop: "Hop-79B"
ui_self_check: "企业财务与办公人员在伪装成ShareFile安全加密文档查阅门户的网页界面上被登录企业邮箱提供方以解锁税务商业附件的话术诱导输入办公邮箱账密。"
---

# [事件] 冒充税务与商业机构发送ShareFile加密财务文件通知诱导员工在克隆邮箱登录页泄密案

## 0. §四.4 界面诱骗一句话自检
> 企业财务与办公人员在伪装成ShareFile安全加密文档查阅门户的网页界面上被登录企业邮箱提供方以解锁税务商业附件的话术诱导输入办公邮箱账密。

## 1. 事件摘要与核心载体
攻击者冒充税务机构或商业伙伴发送ShareFile及Smartsheet机密财务文档共享通知，诱导收件人点击查阅加密消息按钮跳转至仿冒云协作门户，要求选择微软等企业邮箱服务商并输入办公凭据以窃取账户权限。

## 2. 端侧交互行为链（4 阶段）
1. 利用通过邮件认证的账号群发伪装ShareFile加密财务文件通知 → 2. 诱导员工点击查阅加密消息按钮访问仿冒安全文档预览门户 → 3. 界面提示需使用所属企业邮箱服务商账号认证方可解锁附件 → 4. 捕获员工输入的企业邮箱密码用于商业邮件诈骗与内网渗透

## 3. 权威披露原话与界面诱骗信号
> directed to a phishing page posing as a ShareFile login portal

## 4. 3B Agent 端侧防御与检测要点
结合邮件上下文行为意图识别未知钓鱼外链，并在端侧浏览器检测伪装文件共享门户嵌套第三方企业邮箱密码输入框的跨域凭据收集行为。

## 5. 权威一手信源
- [Abnormal AI - Credential Phishing Attack Poses as a Secure Message Shared by the IRS](https://abnormal.ai/threat-intelligence/digest/credential-phishing-attack-poses-as-a-secure-message-shared-by-the-irs)
- [MailGuard - Phishing Attempt Masquerades as Smartsheet File-Share Email](https://www.mailguard.com.au/blog/phishing-attempt-masquerades-as-smartsheet-commercial-credit-file-share-email)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] HTA_ShareFile2026UAC_236a5409]] — 2026-11-28 捕获的 46 KB 商业化高仿 Windows HTA 套件 `Documents_en028.hta`，绘制逼真的 **`ShareFile Secure Document Portal · 2026.4`** 加密文档加载进度条，源码留有 `// CHANGE THIS URL MANUALLY` 与 `var MSI_URL, PREP_MS, UAC_TIMEOUT_MS` 精确卡点配合系统 UAC 提权弹窗诱导点击“是”安装恶意 MSI。
