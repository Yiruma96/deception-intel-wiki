---
title: "[事件] Apple Platform Security《iPhone Text Message Forwarding》：跨端短信同步使失陷Mac获完全磁盘访问后可通杀手机OTP"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-02"
hop: "Hop-145B"
ui_self_check: "Apple官方iPhone短信转发安全文档阐明登录同一Apple Account且开启双因素认证后，iPhone收到的运营商SMS短信会自动加密同步至Mac，揭示为何macOS木马极力诱导Full Disk Access（完全磁盘访问）以直接窃取~/Library/Messages/chat.db内的手机银行OTP。"
---

# [事件] Apple Platform Security《iPhone Text Message Forwarding》：跨端短信同步使失陷Mac获完全磁盘访问后可通杀手机OTP

## 0. §四.4 界面诱骗一句话自检
> Apple官方iPhone短信转发安全文档阐明登录同一Apple Account且开启双因素认证后，iPhone收到的运营商SMS短信会自动加密同步至Mac，揭示为何macOS木马极力诱导Full Disk Access（完全磁盘访问）以直接窃取~/Library/Messages/chat.db内的手机银行OTP。

## 1. 事件摘要与核心载体
Apple官方《iPhone Text Message Forwarding security》说明了Apple生态连续互通中短信转发的自动信任机制：当用户的Mac与iPhone登录同一Apple Account并启用双重认证后，iPhone接收到的传统运营商SMS短信（含银行动态验证码、支付确认码与账号找回码）会自动经iMessage加密通道转发至Mac本地Messages数据库。这一跨端便利机制也带来了显著的级联风险：一旦macOS窃密木马通过假安装器或引导弹窗诱获Full Disk Access（完全磁盘访问）TCC权限，即可直接读取受TCC保护的~/Library/Messages/chat.db，在不感染受害者iPhone的情况下跨端收割全部短信OTP并配合窃取的浏览器Cookie完成盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 受害者的iPhone与Mac登录同一Apple Account并开启Text Message Forwarding，银行与云服务SMS验证码实时同步落地至Mac → 2. macOS窃密木马（或假工具App）通过图文引导诱骗受害者在“系统设置 > 隐私与安全性 > 完全磁盘访问（Full Disk Access）”勾选放行自身或终端进程 → 3. 获权后恶意程序静默读取~/Library/Messages/chat.db，实时提取发往iPhone的短信OTP，叠加已窃取的浏览器Cookie/密码直接接管网银与交易所账户 → 4. 端侧HSDR需对非备份/非杀毒类应用申请Full Disk Access及随后访问Messages数据库（chat.db）的行为触发极高危阻断

## 3. 权威披露核心信号与界面诱骗机制
> iPhone短信转发将运营商SMS验证码自动同步至同账号Mac，使诱获macOS完全磁盘访问（FDA）权限的木马可直接跨端截获手机OTP。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应对任何非系统进程读取~/Library/Messages/chat.db建立专项高敏文件监控，并对低信誉App诱导开启Full Disk Access的行为实施强阻断。

## 5. 权威一手信源
- [iPhone Text Message Forwarding security - Apple Support](https://support.apple.com/guide/security/iphone-text-message-forwarding-security-sec16bb20def/web)
