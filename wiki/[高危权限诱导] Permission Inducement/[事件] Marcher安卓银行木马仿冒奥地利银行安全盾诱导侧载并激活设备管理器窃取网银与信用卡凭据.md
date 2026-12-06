---
title: "[事件] Marcher安卓银行木马仿冒奥地利银行安全盾诱导侧载并激活设备管理器窃取网银与信用卡凭据"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "奥地利与欧洲"
date: "2017-11"
hop: "Hop-81A"
ui_self_check: "受害者在仿冒奥地利银行的反洗钱合规提示页引导下侧载假安全盾应用，并在安装后按分步说明在系统激活页点击启用设备管理器权限。"
---

# [事件] Marcher安卓银行木马仿冒奥地利银行安全盾诱导侧载并激活设备管理器窃取网银与信用卡凭据

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒奥地利银行的反洗钱合规提示页引导下侧载假安全盾应用，并在安装后按分步说明在系统激活页点击启用设备管理器权限。

## 1. 事件摘要与核心载体
银行木马Marcher借仿冒网银页谎称反洗钱新规强制加密验证，诱导侧载假安全盾安卓安装包并激活设备管理器防卸载锁屏特权，进而叠加钓鱼覆盖层。

## 2. 端侧交互行为链（4 阶段）
1. 短链接钓鱼邮件诱导在仿冒奥地利银行网页输入账号密码与手机号 → 2. 弹窗谎称未安装强制要求的安全加密应用将冻结账户诱导扫码侧载安装包 → 3. 分步图文引导开启未知来源安装并在打开应用后点击激活BIND_DEVICE_ADMIN → 4. 驻留桌面伪装官方图标并在启动网银或应用商店时叠加覆盖层窃取银行卡信息

## 3. 权威披露原话与界面诱骗信号
> After successful installation, tap Open and enable the device administrator. Finished!

## 4. 3B Agent 端侧防御与检测要点
结合证书签名与安装源信誉校验，拦截侧载金融同名应用在启动首屏强制索取设备管理器特权的行为。

## 5. 权威一手信源
- [Credential phishing and an Android banking Trojan combine in Austrian mobile attacks - Proofpoint](https://www.proofpoint.com/us/threat-insight/post/credential-phishing-and-android-banking-trojan-combine-austrian-mobile-attacks)
