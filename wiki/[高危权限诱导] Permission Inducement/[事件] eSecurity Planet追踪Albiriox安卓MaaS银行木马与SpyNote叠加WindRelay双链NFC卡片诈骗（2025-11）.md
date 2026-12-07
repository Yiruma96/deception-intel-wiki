# [事件] eSecurity Planet追踪Albiriox安卓MaaS银行木马与SpyNote叠加WindRelay双链NFC卡片诈骗（2025-11）

- **追踪批次**：`Hop-160A`
- **涉及地区**：全球
- **披露/更新时间**：2025-11
- **§0 准入自检**：eSecurity Planet 2025-11-25威胁追踪报道两大高危Android金融诱骗趋势：其一为以MaaS商业模式迅速扩散的Albiriox远控木马（全机接管+黑屏遮罩掏空银行/加密资产）；其二为黑产将SpyNote远控与WindRelay组合形成双木马链，将假银行客服支持诈骗直接升级为实时NFC卡片盗刷（A1+A5+A6+NFC）。

## 1. 机制与诱骗面综述

依据eSecurity Planet 2025年11月25日发布的威胁追踪报道：Android金融木马生态正呈现高度工业化的MaaS分工与双链叠加趋势。一方面，新兴MaaS木马Albiriox通过低门槛租用向全球灰黑产输出完整端侧接管能力，结合无障碍自动点击、银行登录覆盖层与黑屏遮罩，在受害者毫无察觉的实时会话中清空网银与加密货币钱包；另一方面，研究发现攻击者开始在同一受害者手机上串联两款独立木马——先借假银行客服支持话术诱导安装SpyNote获取无障碍与远程控屏权，再在同一终端投放WindRelay实施NFC卡片实时中继，实现对受害者在线账户余额与实体银行卡额度的“双重收割”。

## 2. 端侧四阶段交互链

1. 骗子冒充银行风控客服致电受害者，以“排查异常扣款/升级安全盾”为由诱导下载侧载安装SpyNote或Albiriox MaaS载荷 → 2. 受害者在客服语音一步步指挥下开启无障碍服务与悬浮窗权限，允许恶意应用在屏幕叠加黑屏遮罩或假核验进度条 → 3. 攻击者一方面通过SpyNote/Albiriox实时远程操作受害者网银转走活期余额，另一方面在同一设备上追加部署WindRelay NFC中继组件 → 4. 假客服继续诱导受害者将实体卡贴近手机背板“验证卡片未受损”，借WindRelay同步完成线下NFC盗刷实现二次洗劫

## 3. 核心要点提炼

> Albiriox MaaS黑屏远控与“SpyNote + WindRelay”双木马串联表明，单一远控权限诱导正与实时NFC卡片中继深度合流以最大化单机变现。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需严密拦截无障碍服务活跃期间叠加纯黑/假升级全屏遮罩（Black-screen masking）并同时后台操作网银UI的异常行为，并对同一终端先后侧载远控木马与NFC中继组件的级联安装触发强阻断；3B Agent应对通话中引导侧载安装+贴卡验证的复合话术即时预警。

## 5. 一手验证来源

- [Albiriox Android RAT、世界の銀行・暗号資産ユーザーを標的に - eSecurity Planet](https://www.esecurityplanet.com/ja/threats/news-android-malware-albiriox-ja/)
