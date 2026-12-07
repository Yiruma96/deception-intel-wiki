---
title: "[事件] 英国NCSC 2026凭据安全评估报告量化对比Android、macOS与Windows窃密木马截获短信OTP、手输口令与硬件FIDO2防线边界"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "英国与全球"
date: "2026-07"
hop: "Hop-124A"
ui_self_check: "英国国家网络安全中心（NCSC）2026年实证指出：在受恶意软件感染的终端上，手工输入密码、剪贴板复制口令与Android短信验证码均易被键盘记录或OTP拦截木马窃取，唯有绑定系统凭据管理器与硬件FIDO2方可显著抬高窃密门槛。"
---

# [事件] 英国NCSC 2026凭据安全评估报告量化对比Android、macOS与Windows窃密木马截获短信OTP、手输口令与硬件FIDO2防线边界

## 0. §四.4 界面诱骗一句话自检
> 英国国家网络安全中心（NCSC）2026年实证指出：在受恶意软件感染的终端上，手工输入密码、剪贴板复制口令与Android短信验证码均易被键盘记录或OTP拦截木马窃取，唯有绑定系统凭据管理器与硬件FIDO2方可显著抬高窃密门槛。

## 1. 事件摘要与核心载体
英国国家网络安全中心（NCSC）于2026年7月发布《Comparing the security properties of traditional user credentials and FIDO2 credentials for personal use》技术评估报告：围绕终端恶意软件感染与物理接触两大威胁向量，系统对比传统多因素认证（tMFA）与FIDO2在Windows、macOS、Android及iOS上的真实抗攻击能力；报告指出，尽管移动平台沙箱使一次性全量盗取所有已存凭据较为罕见，但针对金融犯罪定向拦截特定短信OTP验证码的Android恶意软件与针对Windows/macOS的凭据窃密木马持续活跃，凡手工键入或经剪贴板复制的密码均面临键盘记录与剪贴板监听失窃风险，而依托平台受保护凭据管理器与FIDO2通行密钥可有效抵御常规窃密与钓鱼。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者面向Windows/macOS投放全量凭据窃密木马，或面向Android投放定向拦截短信OTP的金融木马 → 2. 当用户手工输入密码、从剪贴板复制口令或依赖短信接收tMFA验证码时触发木马捕获面 → 3. 窃密木马经键盘记录、剪贴板读取或短信/通知监听实时截获单次交易凭据完成资金盗刷 → 4. 迁移至硬件绑定FIDO2凭据与受系统强保护的凭据管理器可从认证协议层削弱诱骗窃密收益

## 3. 权威披露核心信号与界面诱骗机制
> 英国NCSC 2026评估明确：手工输入口令、剪贴板复制凭据及Android短信OTP均无法抵御终端窃密与截码木马，应推动高敏金融认证向硬件FIDO2与受保护凭据管理器迁移。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent与HSDR应对涉金融应用的剪贴板口令监听、短信OTP跨应用读取及手工输入键盘记录实施重点拦截，并引导高风险用户启用FIDO2/Passkey替代短信验证码。

## 5. 权威一手信源
- [Comparing the security properties of traditional user credentials and FIDO2 credentials for personal use - UK NCSC](https://www.ncsc.gov.uk/sites/default/files/2026-07/Comparing-the-security-properties-of-traditional-user-credentials-and-FIDO2-credentials-for-personal-use_0.pdf)
