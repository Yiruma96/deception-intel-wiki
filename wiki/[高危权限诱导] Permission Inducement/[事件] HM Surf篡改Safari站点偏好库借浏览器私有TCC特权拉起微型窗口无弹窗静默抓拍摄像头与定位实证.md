---
title: "[事件] HM Surf篡改Safari站点偏好库借浏览器私有TCC特权拉起微型窗口无弹窗静默抓拍摄像头与定位实证"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-10"
hop: "Hop-90A"
ui_self_check: "前序诱饵载荷在Mac落地后，无需触发系统摄像头或麦克风TCC授权弹窗，仅在屏幕角落闪现极小尺寸Safari窗口即可借浏览器内置私有特权静默抓拍人脸视频流与精确位置。"
---

# [事件] HM Surf篡改Safari站点偏好库借浏览器私有TCC特权拉起微型窗口无弹窗静默抓拍摄像头与定位实证

## 0. §四.4 界面诱骗一句话自检
> 前序诱饵载荷在Mac落地后，无需触发系统摄像头或麦克风TCC授权弹窗，仅在屏幕角落闪现极小尺寸Safari窗口即可借浏览器内置私有特权静默抓拍人脸视频流与精确位置。

## 1. 事件摘要与核心载体
微软威胁情报团队披露macOS TCC绕过机制HM Surf（CVE-2024-44133）：由于苹果原生Safari浏览器持有com.apple.private.tcc.allow私有签名权利（直接豁免系统级摄像头、麦克风、通讯录与定位TCC检查，改由自身PerSitePreferences.db按网站域名维护授权记录），恶意程序通过临时切换用户主目录解除保护后向PerSitePreferences.db写入攻击者域名的全部允许记录，随后拉起极小窗口Safari访问受控页即可零TCC弹窗静默开启摄像头录音与定位追踪。

## 2. 端侧交互行为链（4 阶段）
1. 前置诱骗运行的macOS无特权恶意程序瞄准持有com.apple.private.tcc.allow特权的Safari → 2. 利用目录保护逻辑缺陷修改~/Library/Safari/PerSitePreferences.db将攻击者域名设为全允许 → 3. 以极小化隐蔽窗口启动Safari加载攻击者控制的WebRTC音视频与定位采集网页 → 4. 绕过macOS系统TCC同意弹窗与Safari自身域名询问框静默录制摄像头画面、麦克风与地理位置

## 3. 权威披露原话与界面诱骗信号
> Dubbed HM Surf, attackers override ~/Library/Safari/PerSitePreferences.db and launch Safari in a tiny window to abuse Safari's com.apple.private.tcc.allow entitlement, silently streaming camera, microphone, and geolocation without any TCC user consent popup.

## 4. 3B Agent 端侧防御与检测要点
通过端侧HSDR严密监控非Safari进程调用dscl篡改用户NFSHomeDirectory路径及直接覆写~/Library/Safari/PerSitePreferences.db数据库的TCC绕过行为。

## 5. 权威一手信源
- [New macOS Vulnerability 'HM Surf' Bypasses TCC via Safari PerSitePreferences to Access Camera and Mic](https://www.microsoft.com/en-us/security/blog/2024/10/17/new-macos-vulnerability-hm-surf-could-lead-to-unauthorized-data-access/)
