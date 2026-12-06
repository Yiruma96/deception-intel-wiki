---
title: "[事件] MacRansom勒索即服务剥离标准签名外层伪装实用程序诱导右键绕过Gatekeeper加密用户目录案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-06"
hop: "Hop-86B"
ui_self_check: "受害者下载或从外接U盘打开伪装成普通macOS工具的无签名可执行程序，手动右键点击打开绕过Gatekeeper警告后个人文档被对称加密。"
---

# [事件] MacRansom勒索即服务剥离标准签名外层伪装实用程序诱导右键绕过Gatekeeper加密用户目录案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载或从外接U盘打开伪装成普通macOS工具的无签名可执行程序，手动右键点击打开绕过Gatekeeper警告后个人文档被对称加密。

## 1. 事件摘要与核心载体
FortiGuard Labs披露首个针对macOS平台的勒索软件即服务（RaaS）门户MacRansom，其生成的恶意载荷剥离标准.app捆绑包外层结构并伪装成系统实用工具或外接U盘文件，诱导受害者通过右键菜单点击“打开”手动绕过Gatekeeper无签名阻断；运行后执行反调试与CPU核数沙箱校验，注册LaunchAgents持久化并在预设触发时间加密用户文件索要比特币。

## 2. 端侧交互行为链（4 阶段）
1. 暗网RaaS门户定制生成伪装成实用程序或通过U盘传播的无签名macOS可执行文件 → 2. 诱导终端用户在访达中通过右键打开确认弹窗手动绕过Gatekeeper未签名拦截 → 3. 运行后校验硬件环境排除虚拟机调试并在LaunchAgents创建伪装系统名称的持久化副本 → 4. 到达预设触发日期后采用对称算法批量加密用户目录下的文档文件并弹出比特币赎金邮件提示

## 3. 权威披露原话与界面诱骗信号
> FortiGuard Labs discovered MacRansom, a Ransomware-as-a-Service that targets Mac OS, requiring user interaction to bypass Gatekeeper for unsigned binaries before establishing LaunchAgent persistence and encrypting target files.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR对绕过Gatekeeper首次运行的裸Mach-O无签名程序实施高敏监控，拦截其探测反调试环境、写入隐藏LaunchAgents及批量覆写用户文档的行为。

## 5. 权威一手信源
- [MacRansom: Offered as Ransomware as a Service Targeting Mac OS](https://www.fortinet.com/blog/threat-research/macransom-offered-as-ransomware-as-a-service)
