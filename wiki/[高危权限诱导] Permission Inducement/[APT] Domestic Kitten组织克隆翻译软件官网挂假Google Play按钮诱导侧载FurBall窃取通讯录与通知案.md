---
title: "[APT] Domestic Kitten组织克隆翻译软件官网挂假Google Play按钮诱导侧载FurBall窃取通讯录与通知案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中东（伊朗等）"
date: "2022-10"
hop: "Hop-94A"
ui_self_check: "目标用户访问外观与正版一致的翻译工具克隆网站点击带有Google Play标志的下载按钮，实际直接从攻击者服务器侧载安装伪装翻译APK并按提示批准通讯录与存储权限。"
---

# [APT] Domestic Kitten组织克隆翻译软件官网挂假Google Play按钮诱导侧载FurBall窃取通讯录与通知案

## 0. §四.4 界面诱骗一句话自检
> 目标用户访问外观与正版一致的翻译工具克隆网站点击带有Google Play标志的下载按钮，实际直接从攻击者服务器侧载安装伪装翻译APK并按提示批准通讯录与存储权限。

## 1. 事件摘要与核心载体
ESET披露APT-C-50组织长期运营的Domestic Kitten监控战役新样本FurBall：攻击者像素级克隆合法网站并放置醒目的Google Play徽标按钮，诱导受害者点击直接下载未上架官方商店的伪装翻译应用；应用刻意收敛初始权限请求以降低怀疑，诱导用户同意与翻译工具看似兼容的通讯录、存储与账户同步权限，内置完整剪贴板、通知全文、通话录音与相机抓拍架构供后续指令激活。

## 2. 端侧交互行为链（4 阶段）
1. 克隆合法工具官网并伪造Google Play商店下载按钮诱导目标直接侧载恶意翻译APK → 2. 安装启动时展示低戒心权限弹窗诱导用户批准读取通讯录、外部存储文件与设备同步账户 → 3. 立即枚举上传受害者社交关系网、已装应用清单与存储敏感文件完成前期目标画像 → 4. 内置基于KidLogger演进的剪贴板、全应用通知文本、通话录音与静默拍照模块待命扩展

## 3. 权威披露原话与界面诱骗信号
> ESET逆向分析指出，Domestic Kitten利用挂有虚假Google Play图标的克隆站点分发伪装成翻译软件的FurBall样本，通过温和权限请求骗取用户点击允许以隐蔽搜集通讯录、账户与通知数据。

## 4. 3B Agent 端侧防御与检测要点
通过page-tagger识别网页渲染Google Play官方徽标却直接返回第三方服务器APK下载流的伪装落地页，并结合SG校验开发者证书阻断KidLogger衍生监控代码。

## 5. 权威一手信源
- [Domestic Kitten Campaign Spying with Fake Translation App FurBall - ESET Research](https://www.eset.com/blog/en/research/domestic-kitten-campaign-spying-iranian-citizens-furball-malware/)
