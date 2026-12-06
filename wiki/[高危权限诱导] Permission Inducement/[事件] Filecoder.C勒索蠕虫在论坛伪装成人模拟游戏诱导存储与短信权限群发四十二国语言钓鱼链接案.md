---
title: "[事件] Filecoder.C勒索蠕虫在论坛伪装成人模拟游戏诱导存储与短信权限群发四十二国语言钓鱼链接案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-07"
hop: "Hop-85B"
ui_self_check: "受害者在Reddit与XDA论坛点击伪装成人模拟游戏的下载链接，侧载启动并批准通讯录、短信与存储权限后文件遭RSA加密且手机自动向全通讯录发钓鱼短信。"
---

# [事件] Filecoder.C勒索蠕虫在论坛伪装成人模拟游戏诱导存储与短信权限群发四十二国语言钓鱼链接案

## 0. §四.4 界面诱骗一句话自检
> 受害者在Reddit与XDA论坛点击伪装成人模拟游戏的下载链接，侧载启动并批准通讯录、短信与存储权限后文件遭RSA加密且手机自动向全通讯录发钓鱼短信。

## 1. 事件摘要与核心载体
ESET披露Android/Filecoder.C勒索蠕虫在Reddit与XDA开发者论坛发帖伪装成成人模拟游戏吸引下载，受害者忽略浏览器警告侧载启动并在首屏授予通讯录、发送短信与外部存储读写权限后，木马按系统语言从42种预设模板生成含受害者姓名的个性化钓鱼短信向全部联系人扩散，随后加密设备个人文件弹出比特币勒索界面。

## 2. 端侧交互行为链（4 阶段）
1. 在Reddit与XDA论坛发布伪装成人模拟游戏的诱饵帖与二维码短链诱骗下载安装包 → 2. 用户启动伪装游戏界面并按运行时权限弹窗提示授予通讯录、短信发送与存储权限 → 3. 读取通讯录匹配手机系统语种以42种语言向所有联系人静默群发带木马链接的短信 → 4. 采用混合公钥算法加密存储卡图像与办公文档并在前台展示多语言比特币赎金索要界面

## 3. 权威披露原话与界面诱骗信号
> Within the campaign we discovered, Android/Filecoder.C has been distributed via malicious posts on Reddit and the XDA Developers forum, spreads further via SMS with malicious links sent to all contacts in the victim's contact list, and encrypts most user files on the device.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR拦截游戏娱乐类侧载应用在启动初期同时调用通讯录遍历群发短信与全盘目录批量文件重命名加密的异常行为。

## 5. 权威一手信源
- [Android ransomware is back: Android/Filecoder.C analysis](https://www.welivesecurity.com/2019/07/29/android-ransomware-back/)
