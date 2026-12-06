---
title: "[事件] HummingBad与Yispecter跨安卓与苹果双端伪造系统更新及企业证书信任弹窗感染千万终端案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2016-07"
hop: "Hop-89B"
ui_self_check: "安卓用户浏览网站时弹出伪造系统更新提示诱导侧载，苹果用户则被成人播放器页面诱导点击信任企业级开发者证书，导致全球超千万台移动终端沦为持久广告与静默装包肉鸡。"
---

# [事件] HummingBad与Yispecter跨安卓与苹果双端伪造系统更新及企业证书信任弹窗感染千万终端案

## 0. §四.4 界面诱骗一句话自检
> 安卓用户浏览网站时弹出伪造系统更新提示诱导侧载，苹果用户则被成人播放器页面诱导点击信任企业级开发者证书，导致全球超千万台移动终端沦为持久广告与静默装包肉鸡。

## 1. 事件摘要与核心载体
Check Point深度追踪由同一商业团队运营的跨平台移动恶意矩阵HummingBad（Android）与Yispecter（iOS）：在Android端通过恶意网站驱动下载与伪造系统更新提示诱导超1000万名用户侧载恶意包获取持久驻留权（月均非法广告与装包营收达30万美元）；在iOS端则复用同一C2基础设施分发伪装视频播放器，诱导用户在系统设备管理中手动点击信任滥用的企业开发者签名证书安装不可删流氓组件。

## 2. 端侧交互行为链（4 阶段）
1. 被劫持与成人流媒体网站针对Android弹出假系统更新下载框、针对iOS推送企业签名播放器 → 2. 诱导Android用户开启未知来源侧载、诱导iOS用户在设置中点击信任企业级开发者证书 → 3. Android端尝试持久驻留系统分区，iOS端注册隐藏图标WebClip与后台组件接管默认页面 → 4. 双端统一受控高频弹出欺诈全屏广告并在后台静默下载安装推广应用牟取暴利

## 3. 权威披露原话与界面诱骗信号
> HummingBad infected over 10 million Android devices via drive-by downloads and fake update lures while sharing C2 infrastructure with iOS malware Yispecter, which abused enterprise certificates to trick users into installing persistent fraudulent apps.

## 4. 3B Agent 端侧防御与检测要点
双端联动通过page-tagger拦截网页伪造系统升级与视频解码器侧载落地页，并在终端侧严控非所属组织Enterprise企业开发者证书手动信任与未知来源装包。

## 5. 权威一手信源
- [From HummingBad to Worse: In-Depth Analysis of the HummingBad and Yispecter Mobile Campaign](https://blog.checkpoint.com/research/from-hummingbad-to-worse-new-in-depth-details-and-analysis-of-the-hummingbad-andriod-malware-campaign/)
