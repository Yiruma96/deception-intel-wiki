---
title: "[事件] Ginp安卓银行木马伪装验证与播放工具诱导无障碍自授默认短信角色并伪造收件箱银行通知案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "西班牙与欧洲"
date: "2020-02"
hop: "Hop-83A"
ui_self_check: "受害者在运行伪装成谷歌验证器或Flash播放器的安卓应用时，被安全组件激活提示诱导开启无障碍服务，导致默认短信应用角色被接管并在收件箱收到凭空伪造的银行异常风控短信。"
---

# [事件] Ginp安卓银行木马伪装验证与播放工具诱导无障碍自授默认短信角色并伪造收件箱银行通知案

## 0. §四.4 界面诱骗一句话自检
> 受害者在运行伪装成谷歌验证器或Flash播放器的安卓应用时，被安全组件激活提示诱导开启无障碍服务，导致默认短信应用角色被接管并在收件箱收到凭空伪造的银行异常风控短信。

## 1. 事件摘要与核心载体
Ginp木马伪装验证与播放工具诱导开启无障碍服务并自动切换为默认短信应用，向系统收件箱凭空写入伪造的银行账户受限短信，诱骗受害者打开网银触发双步覆盖层盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 伪装Google验证器或播放器安装包诱导西班牙等欧洲用户侧载运行 → 2. 首屏弹窗诱导开启无障碍服务并自动将自身设为ROLE_SMS默认短信应用 → 3. 向原生短信收件箱插入伪造的银行账户冻结或异常交易提醒短信 → 4. 受害者受惊打开手机银行核查时立即叠加双阶段钓鱼覆盖层窃取登录凭据与卡密

## 3. 权威披露原话与界面诱骗信号
> The malware was able to perform overlay attacks and become the default SMS app through the abuse of the Accessibility Service.

## 4. 3B Agent 端侧防御与检测要点
阻断无障碍服务自动接管默认短信角色的行为，并审计默认短信应用在无基站入站记录下向收件箱本地伪造写入金融通知短信。

## 5. 权威一手信源
- [Ginp mobile Trojan fakes incoming SMS messages - Kaspersky](https://www.kaspersky.com/blog/ginp-mobile-banking-trojan/32478/)
- [Ginp - A malware patchwork borrowing from Anubis - Threat Fabric](https://www.threatfabric.com/blogs/ginp_a_malware_patchwork_borrowing_from_anubis)
