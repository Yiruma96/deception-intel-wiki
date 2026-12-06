---
title: "[事件] MaaS远控木马SilabRAT（SnappyClient）借ClickFix诱导落地：结合HVNC隐藏桌面与浏览器配置克隆绕过MFA及硬件绑定窃取加密资产案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-112B"
ui_self_check: "攻击者借垃圾邮件与ClickFix复制粘贴诱骗落地SilabRAT（商号SnappyClient），后台拉起HVNC隐藏虚拟桌面并克隆受害者完整浏览器配置，直接复用活跃登录会话绕过MFA与设备指纹绑定，再以内置爆破器解锁加密钱包。"
---

# [事件] MaaS远控木马SilabRAT（SnappyClient）借ClickFix诱导落地：结合HVNC隐藏桌面与浏览器配置克隆绕过MFA及硬件绑定窃取加密资产案

## 0. §四.4 界面诱骗一句话自检
> 攻击者借垃圾邮件与ClickFix复制粘贴诱骗落地SilabRAT（商号SnappyClient），后台拉起HVNC隐藏虚拟桌面并克隆受害者完整浏览器配置，直接复用活跃登录会话绕过MFA与设备指纹绑定，再以内置爆破器解锁加密钱包。

## 1. 事件摘要与核心载体
综合 Infosecurity Magazine（2026 年 6 月报道）与 Broadcom Symantec 威胁防护通报，揭示了由暗网作者 `o1oo1` 以 MaaS 模式售卖的高级金融远控木马 **`SilabRAT`**（商业品牌名 **`SnappyClient`**，2025 年底现身黑市）的端侧会话接管链。该木马广泛借钓鱼邮件与 ClickFix 剪贴板粘贴诱骗落地，核心战术直击现代 Web 多因素认证（MFA）与密码学设备绑定（Device Binding）的薄弱环节：一方面部署**隐藏虚拟网络计算（`HVNC`）**在受害者毫无察觉的后台桌面开展实时交互操控，另一方面执行**浏览器配置文件克隆（Browser Profile Cloning）**精准复刻受害者活跃身份会话；针对加密资产用户，其控制面板更内置自动化密码破解器，利用从浏览器收割的已保存凭据字典自动尝试解锁本地加密钱包文件实现资产清零。

## 2. 端侧交互行为链（4 阶段）
1. **L0 垃圾邮件与ClickFix剪贴板粘贴诱导落地**：通过伪造验证或故障修复界面诱骗目标手动执行命令装入 `SilabRAT`（`SnappyClient`）。
2. **L1 静默建立HVNC隐藏交互桌面**：在用户无感知的后台桌面会话中启动隐藏远程控制通道，规避前台视觉察觉。
3. **L2 浏览器Profile完整克隆绕过MFA与设备绑定**：复制受害者当前已通过强认证的浏览器配置与会话状态，在本机环境直接冒充合法身份登录交易所与网银。
4. **L4 内置凭据字典自动爆破解锁加密钱包**：将窃取的浏览器密码导入控制面板内置破解模块，自动尝试解锁加密钱包密钥库完成链上转币。

## 3. 权威披露原话与界面诱骗信号
> Broadcom 与 Group-IB 联合揭示，SilabRAT 借 ClickFix 诱导落地后，利用 HVNC 隐藏桌面与浏览器配置克隆直接在受害者本机复用活跃会话，轻松绕过了 MFA 与加密设备绑定保护。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：在端侧检测 `SilabRAT`/`SnappyClient` 关联行为特征及非浏览器进程批量复制浏览器 `User Data`/`Default` 会话目录的异常文件操作。
- **page-tagger（页面打标）**：拦截通过钓鱼邮件跳转后呈现 ClickFix 复制粘贴指令的伪验证页，切断 MaaS 远控入口。
- **HSDR + 3B Agent**：监控后台创建隐藏桌面会话（HVNC）并加载克隆浏览器配置文件的异常进程树，对加密钱包扩展目录与本地密钥库访问施加独立硬件确认保护。

## 5. 权威一手信源
- [New SilabRAT (SnappyClient) MaaS Trojan Uses HVNC & Browser Profile Cloning to Hijack Sessions & Steal Crypto - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/silabrat-trojan-session-hijacking/)
- [SilabRAT (SnappyClient) Protection Bulletin: ClickFix Delivery, HVNC, MFA Bypass & Integrated Wallet Password Cracker - Broadcom Symantec](https://www.broadcom.com/support/security-center/protection-bulletin/silabrat-malware)
