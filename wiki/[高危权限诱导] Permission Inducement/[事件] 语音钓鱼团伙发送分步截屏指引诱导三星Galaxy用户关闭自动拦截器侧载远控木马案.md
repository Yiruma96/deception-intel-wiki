---
title: "[事件] 语音钓鱼团伙发送分步截屏指引诱导三星Galaxy用户关闭自动拦截器侧载远控木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "韩国与新加坡"
date: "2024-08"
hop: "Hop-81B"
ui_self_check: "受害者在三星手机系统安全与隐私设置界面中，被假冒客服或政务人员的核验办贷话术及截屏教程诱导，手动关闭了自动拦截器防护开关并侧载恶意安装包。"
---

# [事件] 语音钓鱼团伙发送分步截屏指引诱导三星Galaxy用户关闭自动拦截器侧载远控木马案

## 0. §四.4 界面诱骗一句话自检
> 受害者在三星手机系统安全与隐私设置界面中，被假冒客服或政务人员的核验办贷话术及截屏教程诱导，手动关闭了自动拦截器防护开关并侧载恶意安装包。

## 1. 事件摘要与核心载体
语音钓鱼团伙针对三星Galaxy用户发送分步截屏教程，以消费补贴与金融核验为诱饵，诱导受害者进入系统安全与隐私菜单手动关闭自动拦截器开关以侧载远控木马。

## 2. 端侧交互行为链（4 阶段）
1. 诈骗团伙发送伪装民生补贴或低息贷款核验短信诱导三星手机用户点击链接下载专案应用 → 2. 系统内置Samsung Auto Blocker自动拦截器弹出未授权来源阻断警告阻止安装包运行 → 3. 骗子通过语音通话配合分步截屏教程诱骗受害者依次打开设置与安全隐私菜单手动关闭自动拦截器开关 → 4. 防护解除后受害者完成恶意远控应用侧载安装并被窃取金融账户与身份隐私数据

## 3. 权威披露原话与界面诱骗信号
> If you try to install an app from an unauthorized source, a warning message will be displayed, and the app will not be installed. This feature effectively prevents the installation of malicious apps, which are the main attack route for voice phishing.

## 4. 3B Agent 端侧防御与检测要点
在陌生通话或即时通讯活跃期间锁定系统安全与隐私菜单中的自动拦截器开关，识别并阻断跨应用分步关闭指引。

## 5. 权威一手信源
- [Samsung Auto Blocker | Fundamentals - Samsung Knox Documentation](https://docs.samsungknox.com/admin/fundamentals/whitepaper/samsung-knox-mobile-security/system-security/samsung-auto-blocker/)
- [소비쿠폰 조회·신청 사칭 스미싱 소비자경보 상향 - 금융위원회](https://www.fsc.go.kr/po010101/85338?srchCtgry=&curPage=1&srchKey=&srchText=&srchBeginDt=&srchEndDt=)
- [Malware scam cases dip but Android users in S'pore still try to install high number of risky apps | The Straits Times](https://www.straitstimes.com/tech/android-users-in-singapore-try-to-install-high-number-of-dangerous-apps-despite-dip-in-malware-scams)
