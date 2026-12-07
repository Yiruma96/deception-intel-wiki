# [事件] Cleafy披露Mirax安卓银行远控与住宅代理木马（2026-06）：动态HTML悬浮窗、VNC控屏与无须无障碍即可运行的SOCKS5代理节点

- **追踪批次**：`Hop-161A`
- **涉及地区**：全球
- **披露/更新时间**：2026-06
- **§0 准入自检**：Cleafy 2026-06-05深度情报披露自2026年3月起活跃的新型Android银行远控木马Mirax：除传统动态HTML银行/加密悬浮窗、VNC远控、短信截获与锁屏凭证窃取（A1+A4+A5）外，还内置SOCKS5住宅代理模块——即便受害者拒绝授予无障碍服务权限，仍可在后台静默将受害者手机变现为住宅代理节点。

## 1. 机制与诱骗面综述

依据Cleafy 2026年6月5日发布的《Mirax Android RAT: when banking trojans become residential proxies》报告：在2026年3月执法部门与Google相继捣毁SocksEscort与IPIDEA大型非法住宅代理网络后，移动黑产迅速将住宅代理基础设施直接内嵌进银行木马。Mirax具备TeaBot、Albiriox与PlayPraetor等现代银行木马的全套能力（动态HTML登录悬浮窗、VNC实时远控、短信OTP拦截、击键记录与锁屏PIN窃取），但独创“双收益兜底”架构：即使受害者识破了无障碍服务诱导弹窗并拒绝授权、导致完整RAT与自动转账模块未能激活，其内嵌的SOCKS5代理模块依然可在普通网络权限下静默驻留后台，将受害者的干净家庭宽带/蜂窝IP出租给其他攻击团伙用于撞库与金融欺诈，实现“一次侧载、绝不空手”。

## 2. 端侧四阶段交互链

1. 攻击者通过钓鱼链接或仿冒应用诱导受害者侧载安装Mirax APK，启动后优先弹出引导窗索取无障碍服务、悬浮窗与短信读取权限 → 2. 若受害者授予无障碍权限，Mirax立即激活全功能银行木马模块，在打开金融/加密App时覆盖动态HTML钓鱼页、截获短信并开启VNC远控 → 3. 若受害者警惕并拒绝无障碍授权，Mirax并不退出，而是静默拉起内置SOCKS5代理守护模块并注册至地下住宅代理池 → 4. 受害者终端在不知情下持续替黑产转发恶意流量，甚至在同设备后续发起银行登录时为欺诈交易提供高度可信的本地住宅IP上下文

## 3. 核心要点提炼

> Mirax将动态HTML银行悬浮窗/VNC远控与内置SOCKS5住宅代理熔合，即使A1无障碍诱导被拒绝仍可通过低权限后台代理持续变现，倒逼端侧在侧载与网络层实施双防。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态检测中对非代理类侧载APK内嵌SOCKS5转发逻辑叠加无障碍/VNC/Overlay组件直接高危拦截；HSDR需监控新装普通应用在未获无障碍授权后却建立持久化反向SOCKS5隧道并高频中转外部目标流量的异常网络行为；3B Agent应对任何侧载后索要无障碍权限的应用提示彻底卸载而非仅拒绝单次权限。

## 5. 一手验证来源

- [Mirax Android RAT: when banking trojans become residential proxies - Cleafy](https://www.cleafy.com/insights/mirax-android-rat-banking-trojan-residential-proxy)
