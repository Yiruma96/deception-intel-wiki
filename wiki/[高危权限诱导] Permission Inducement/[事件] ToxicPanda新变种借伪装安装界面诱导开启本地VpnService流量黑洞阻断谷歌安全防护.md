---
title: "[事件] ToxicPanda新变种借伪装安装界面诱导开启本地VpnService流量黑洞阻断谷歌安全防护"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与拉美"
date: "2026-08"
hop: "Hop-81A"
ui_self_check: "受害者在伪装应用内置网页渲染的假安装界面中，被环境安全配置提示诱导点击确定系统弹出的VpnService连接请求框以及后续无障碍与设备管理器授权页。"
---

# [事件] ToxicPanda新变种借伪装安装界面诱导开启本地VpnService流量黑洞阻断谷歌安全防护

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装应用内置网页渲染的假安装界面中，被环境安全配置提示诱导点击确定系统弹出的VpnService连接请求框以及后续无障碍与设备管理器授权页。

## 1. 事件摘要与核心载体
银行木马ToxicPanda释放器借伪装安装页诱导批准VpnService连接请求弹窗，建立本地黑洞阻断谷歌防护校验后诱导无障碍与设备管理器权限。

## 2. 端侧交互行为链（4 阶段）
1. 云存储链接分发释放器安卓安装包并展示网页伪装安装进度界面 → 2. 诱导确认系统VpnService连接请求弹窗建立本地黑洞阻断安全组件联网 → 3. 离线解密释放核心载荷并采用无障碍L2与BIND_DEVICE_ADMIN话术诱导授权 → 4. 自动配对无线调试并叠加三百余家金融机构钓鱼层盗刷资金

## 3. 权威披露原话与界面诱骗信号
> Operating as a dropper, the malware first requests VPN service privileges to block network communication from Google Play and Google Play Services on the victim's device. To achieve this, it presents a fake installation interface (Figure 1) through a WebView and prompts the victim to grant VPN permissions.

## 4. 3B Agent 端侧防御与检测要点
拦截非网络工具释放器拉起空路由VpnService屏蔽系统安全服务域名并静默安装子包的行为。

## 5. 权威一手信源
- [The ToxicPanda Never Sleeps: ToxicPanda 2.0 Prepares its Next Strike on Mobile - Zimperium](https://zimperium.com/blog/the-toxicpanda-never-sleeps-toxicpanda-2-0-prepares-its-next-strike-on-mobile)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Veltrix_2026AOSPKeySDK35_b535b8c3|[sample] Android_Veltrix_2026AOSPKeySDK35_b535b8c3（2026-12-03 Veltrix Android 15双签发产线实样：AOSP公开测试密钥签发Mparivahan NextGen与内存DEX加载）]]（`sha256:b535b8c3f086` · 本地实样已落盘）
- [[samples/[sample] Android_Veltrix_2026GoogleMeetVPN_9Perm_185696bf|[sample] Android_Veltrix_2026GoogleMeetVPN_9Perm_185696bf（2026-12-03 Veltrix 9权限假Google Meet高危安全补丁投放器：零无障碍+VPN服务+泄露AOSP密钥）]]（`sha256:185696bf7ab9` · 本地实样已落盘）
- [[samples/[sample] Android_AetherC2_2026BlackoutVPN_7Perm_f1110340|[sample] Android_AetherC2_2026BlackoutVPN_7Perm_f1110340（2026-12-05 AetherC2 7权限零无障碍投放器Ricardo：BadPack+BlackoutVpnService流量黑洞+多语种假Play更新）]]（`sha256:f1110340ebd5` · 本地实样已落盘）
