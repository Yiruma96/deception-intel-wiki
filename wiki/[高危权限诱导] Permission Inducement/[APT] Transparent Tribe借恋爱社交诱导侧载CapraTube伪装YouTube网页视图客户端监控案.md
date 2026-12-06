---
title: "[APT] Transparent Tribe借恋爱社交诱导侧载CapraTube伪装YouTube网页视图客户端监控案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "南亚"
date: "2025-04"
hop: "Hop-96A"
ui_self_check: "目标在社交平台结识自称“Piya Sharma”的网友后点开对方发来的专属YouTube视频安装包，打开后虽然能用内置网页视图看视频，但启动时批准的相机、麦克风、短信与电话权限已被用于在后台偷录画面并拦截短信。"
---

# [APT] Transparent Tribe借恋爱社交诱导侧载CapraTube伪装YouTube网页视图客户端监控案

## 0. §四.4 界面诱骗一句话自检
> 目标在社交平台结识自称“Piya Sharma”的网友后点开对方发来的专属YouTube视频安装包，打开后虽然能用内置网页视图看视频，但启动时批准的相机、麦克风、短信与电话权限已被用于在后台偷录画面并拦截短信。

## 1. 事件摘要与核心载体
SentinelLabs揭露巴基斯坦背景APT组织Transparent Tribe（APT36）武器化伪造视频客户端的CapraTube行动：攻击者使用虚拟女性人设（如“Piya Sharma”）开展婚恋社交工程，诱导军政及敏感岗位目标在Google Play之外侧载名为yt.apk、YouTube_052647.apk或Piya Sharma.apk的应用；启动后MainActivity通过WebView直接加载真实的移动端YouTube网页（或指定个人频道）维持正常观影假象，而底层CapraRAT框架借用户启动时放行的CAMERA、RECORD_AUDIO、短信、通话记录与定位权限，按需执行前后置摄像头静默录像、截屏、拦截入站短信及覆写GPS网络设置。

## 2. 端侧交互行为链（4 阶段）
1. 利用婚恋交友虚拟人设私信发送外部链接，诱导受害者侧载冠以YouTube图标的第三方APK → 2. 首次启动集中请求前后置相机、麦克风录音、精确位置、通话记录与短信收发拦截权限 → 3. 主界面调用内嵌WebView渲染真实YouTube移动版网页播放视频，掩盖其非原生官方客户端的破绽 → 4. 后台TCP加密通道连接C2高端口，静默触发双向摄像头录影、环境拾音、屏幕截图与短信阻断

## 3. 权威披露原话与界面诱骗信号
> SentinelLabs与安全通告指出，Transparent Tribe借助恋爱钓鱼话术诱骗目标在官方商店外安装伪装YouTube的CapraTube应用，前台仅以WebView加载视频页面充当诱饵，后台则滥用获批的麦克风、双摄与短信电话权限实施全天候监控。

## 4. 3B Agent 端侧防御与检测要点
在端侧通过SG校验冒用YouTube品牌名称与图标但包名及签名非Google官方、且主界面仅为简陋WebView套壳却索取双摄录音与短信拦截高危权限组合的侧载APK，在安装前直接阻断。

## 5. 权威一手信源
- [CapraTube | Transparent Tribe's CapraRAT Mimics YouTube to Hijack Android Phones - SentinelOne](https://www.sentinelone.com/labs/capratube-transparent-tribes-caprarat-mimics-youtube-to-hijack-android-phones/)
- [Security Advisory ngCERT-2023-0037: Fake YouTube Android Apps Used to Spread CapraRAT Malware](https://csirt.ncc.gov.ng/index.php/resources/security-advisories/162-fake-youtube-android-apps-used-to-spread-malware)
