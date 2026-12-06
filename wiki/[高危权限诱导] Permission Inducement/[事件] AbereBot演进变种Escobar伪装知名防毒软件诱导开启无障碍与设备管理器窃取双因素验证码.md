---
title: "[事件] AbereBot演进变种Escobar伪装知名防毒软件诱导开启无障碍与设备管理器窃取双因素验证码"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧美等十八国"
date: "2022-03"
hop: "Hop-81A"
ui_self_check: "受害者下载并打开仿冒防毒软件名称与图标的恶意应用后，在安全病毒查杀初始化提示诱导下授予无障碍服务、禁用键盘锁与多项高危运行时权限。"
---

# [事件] AbereBot演进变种Escobar伪装知名防毒软件诱导开启无障碍与设备管理器窃取双因素验证码

## 0. §四.4 界面诱骗一句话自检
> 受害者下载并打开仿冒防毒软件名称与图标的恶意应用后，在安全病毒查杀初始化提示诱导下授予无障碍服务、禁用键盘锁与多项高危运行时权限。

## 1. 事件摘要与核心载体
银行木马AbereBot变种Escobar冒充防毒软件安卓安装包，以查杀防护为饵用无障碍L2话术诱导开启无障碍与禁用锁屏权限，窃取动态口令控屏。

## 2. 端侧交互行为链（4 阶段）
1. 第三方链接分发仿冒知名防毒软件图标与名称的Escobar安卓安装包 → 2. 首屏以启用防毒扫描为由采用无障碍L2话术诱导开启无障碍服务及短信等权限 → 3. 驻留后台拦截通知与按键记录并限制用户进入系统应用详情页卸载该木马 → 4. 实时抓取Google Authenticator动态口令并结合VNC控屏与网银覆盖层盗取资金

## 3. 权威披露原话与界面诱骗信号
> Cyble Research Labs has identified new features in this Aberebot variant, such as stealing data from Google Authenticator and taking the control of compromised device screens using VNC, etc.

## 4. 3B Agent 端侧防御与检测要点
核验安全防护应用数字签名，拦截非官方防毒软件通过无障碍读取身份验证器界面动态口令的行为。

## 5. 权威一手信源
- [AbereBot Returns As Escobar - Cyble](https://cyble.com/blog/aberebot-returns-as-escobar/)
- [Escobar is the new Android banking Trojan we've met before - Malwarebytes](https://www.malwarebytes.com/blog/news/2022/03/escobar-is-the-new-android-banking-trojan-weve-met-before)

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] AbereBot_com.example.autoclicker_b27e363d.md`](./samples/%5Bsample%5D%20AbereBot_com.example.autoclicker_b27e363d.md) — 全明文源码 + 真机 UTG 实测（冷启动 `http.proxyHost` 反代理自杀 + L0 零铺垫 1 步裸跳无障碍设置 + 双连发 Toast `Please enable Flash Player!` + 模糊描述 `make it working right` + 自动点 ALLOW）
