---
title: "[事件] 仿冒微软SSO钓鱼邮件投递苹果mobileconfig描述文件一键同步注入恶意IMAP邮箱与2080端口CardDAV通讯录窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球苹果macOS与iOS办公用户"
date: "2025-05"
hop: "Hop-105B"
ui_self_check: "办公用户在Mac或iPhone收到仿冒Microsoft单点登录通知的钓鱼邮件，打开附件.mobileconfig描述文件看到假成功加载页并在系统设置批准安装后，本机Apple Mail、通讯录与日历被自动绑定至攻击者服务器，全量联系人姓名电话经非标2080端口实时双向同步外泄。"
---

# [事件] 仿冒微软SSO钓鱼邮件投递苹果mobileconfig描述文件一键同步注入恶意IMAP邮箱与2080端口CardDAV通讯录窃密案

## 0. §四.4 界面诱骗一句话自检
> 办公用户在Mac或iPhone收到仿冒Microsoft单点登录通知的钓鱼邮件，打开附件.mobileconfig描述文件看到假成功加载页并在系统设置批准安装后，本机Apple Mail、通讯录与日历被自动绑定至攻击者服务器，全量联系人姓名电话经非标2080端口实时双向同步外泄。

## 1. 事件摘要与核心载体
安全研究人员完整拆解一起滥用苹果原生账户同步配置描述文件（`.mobileconfig`）实施低交互持续窃密的精细钓鱼战役：攻击者伪造Microsoft官方邮件并附带包含`live.microsoft.outh.sso`欺骗性子域名的跳转脚本与恶意`.mobileconfig`文件；受害者受页面假成功/加载界面诱导在macOS `System Settings > Profiles`（或iOS `VPN & Device Management`）批准安装该描述文件后，系统内置的三大原生载荷被同时激活——（1）`com.apple.mail.managed`自动向Apple Mail添加受攻击者控制的IMAP/SMTP账户（端口993/465）；（2）**`com.apple.carddav.account`**通过规避常规流量检测的非标`2080`端口将受害者整套通讯录（姓名、手机号、邮箱）通过CardDAV协议自动同步外传至`mail.blutr[.]gr`；（3）`com.apple.caldav.account`同步接管用户CalDAV企业与私人日历日程，最后再重定向至高仿微软登录页二次收割口令。

## 2. 端侧交互行为链（4 阶段）
1. 发送仿冒Microsoft账户验证的钓鱼邮件，诱导macOS与iOS用户打开附带的`.mobileconfig`配置描述文件 → 2. 用户在系统设置描述文件面板点击安装后，恶意描述文件一次性下发`mail.managed`、`carddav.account`与`caldav.account`三类账户载荷 → 3. 原生通讯录与日历守护进程在后台自动连接攻击者服务器（其中CardDAV走非标2080端口规避检测），静默全量同步上传联系人与日程 → 4. 紧接着展示带跟踪Token预填账号的假加载页跳转高仿Microsoft SSO登录门户，完成企业邮箱密码的闭环收割

## 3. 权威披露原话与界面诱骗信号
> 针对Apple .mobileconfig钓鱼行动的载荷拆解证实，仿冒微软的描述文件一旦被用户在系统Profiles面板安装，即自动配置恶意IMAP/SMTP邮箱、非标2080端口CardDAV通讯录同步与CalDAV日历接入，在绕过传统钓鱼检测的同时持久窃取联系人与邮件日程。

## 4. 3B Agent 端侧防御与检测要点
在企业邮件网关与端侧page-tagger层直接拦截外部来源包含`com.apple.carddav.account` / `com.apple.caldav.account` / `com.apple.mail.managed`复合账户同步载荷且指向陌生非标端口（如2080）的`.mobileconfig`附件。

## 5. 权威一手信源
- [Analysis of a Microsoft-Impersonating Phishing Campaign Using Apple .mobileconfig Profiles for Mail, CardDAV & CalDAV Exfiltration - GitHub](https://github.com/osaljehani/phishing-apple-mobileconfig-breakdown)
