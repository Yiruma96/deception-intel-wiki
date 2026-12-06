---
title: "[事件] 奇安信壳封装RTO罚单木马谎称监控网络诱导确认BIND_VPN_SERVICE实施本机中间人窃密与WhatsApp裂变案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度与南亚"
date: "2026-01"
hop: "Hop-100A"
ui_self_check: "受害者点开WhatsApp收到的交通违章RTO Challan安装包，应用在启动时公然弹出系统“连接请求”对话框声称需建立VPN连接监控网络状态，点击确定后整机金融通信即落入本机中间人隧道，且手机自动通过WhatsApp向好友群发同一木马。"
---

# [事件] 奇安信壳封装RTO罚单木马谎称监控网络诱导确认BIND_VPN_SERVICE实施本机中间人窃密与WhatsApp裂变案

## 0. §四.4 界面诱骗一句话自检
> 受害者点开WhatsApp收到的交通违章RTO Challan安装包，应用在启动时公然弹出系统“连接请求”对话框声称需建立VPN连接监控网络状态，点击确定后整机金融通信即落入本机中间人隧道，且手机自动通过WhatsApp向好友群发同一木马。

## 1. 事件摘要与核心载体
移动恶意软件逆向实证剖析了一款盗用商用企业级加壳混淆（控制流平坦化）逃避静态查杀、并在WhatsApp生态蠕虫式自传播的`RTO Challan.apk`金融劫持样本：尽管DEX代码被高强度加密，二进制`AndroidManifest.xml`仍暴露出违背交通罚单业务逻辑的两大致命权限组合——`android.permission.BIND_VPN_SERVICE`与`android.permission.REQUEST_INSTALL_PACKAGES`（配合`com.hd.media.InstallerReceiver`系统事件广播接收器）；受害者启动应用查询罚单时被诱导点击确认系统VPN连接弹窗，木马瞬间在本机建立中间人（MitM）流量隧道直接截取网银凭据与2FA动态码，同时利用安装未知包权限静默落地二级模块操控WhatsApp向全通讯录自动群发钓鱼APK。

## 2. 端侧交互行为链（4 阶段）
1. 借熟人失陷WhatsApp账号自动群发伪装交通罚单的加壳`RTO Challan.apk`，利用商业壳混淆绕过传统特征码查杀 → 2. 启动首屏触发Android原生`VpnService`“连接请求”弹窗，以校验政务专网连接为幌子诱导用户点击“确定” → 3. 在受害者本机建立全流量中间人（MitM）劫持位置，直接截获转发金融应用登录凭据与双因素认证码 → 4. 联动`REQUEST_INSTALL_PACKAGES`与`InstallerReceiver`拉起二阶段载荷，自动化操控本机WhatsApp继续向联系人裂变扩散

## 3. 权威披露原话与界面诱骗信号
> 针对加壳RTO Challan.apk的清单与行为逆向证实，该伪装交通罚单的应用同时索取BIND_VPN_SERVICE与REQUEST_INSTALL_PACKAGES权限：一旦受害者点击接受VPN连接请求弹窗，即在自身设备上赋予攻击者中间人劫持地位以窃取网银凭据，并释放二级载荷操控WhatsApp自动群发传播。

## 4. 3B Agent 端侧防御与检测要点
无论APK采用何种商用壳加密DEX，`AndroidManifest.xml`明文声明不可隐藏：端侧SG对任何非VPN工具类侧载包同时声明`BIND_VPN_SERVICE`与`REQUEST_INSTALL_PACKAGES`的畸形组合直接在安装阶段一票否决。

## 5. 权威一手信源
- [Malware Analysis: Deconstructing Packed RTO Challan.apk Abusing BIND_VPN_SERVICE & InstallerReceiver](https://medium.com/@rudrachoudhary65/malware-analysis-deconstructing-rto-challan-apk-355f4e6aa4fc)
