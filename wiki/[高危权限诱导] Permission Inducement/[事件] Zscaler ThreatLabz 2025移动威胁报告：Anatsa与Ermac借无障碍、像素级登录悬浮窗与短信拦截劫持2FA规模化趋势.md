# [事件] Zscaler ThreatLabz 2025移动威胁报告：Anatsa与Ermac借无障碍、像素级登录悬浮窗与短信拦截劫持2FA规模化趋势

- **追踪批次**：`Hop-160A`
- **涉及地区**：全球
- **披露/更新时间**：2025-11
- **§0 准入自检**：Zscaler ThreatLabz 2025-11-05年度移动威胁报告系统汇总Anatsa、Ermac等主流Android银行木马的核心诱骗三板斧：检测目标银行App启动弹出像素级伪造登录悬浮窗（A5）、借短信权限读取并隐藏OTP验证码击穿2FA（A4），以及滥用无障碍服务自动化盗刷（A1）。

## 1. 机制与诱骗面综述

依据Zscaler ThreatLabz 2025年11月5日发布的《ThreatLabz 2025 Mobile, IoT & OT Report》：现代Android银行木马已将三大UI与权限诱骗技术标准化并规模化分发——其一，Overlay叠加攻击在监测到受害者打开合法银行App的瞬间无缝覆盖像素级高仿登录界面窃取账号密码；其二，以Ermac为代表的木马诱导授予短信读写权限，在截获银行发来的2FA一次性验证码（OTP）的同时静默隐藏通知以防受害者察觉；其三，以Anatsa为代表的木马伪装为PDF阅读器、文档清理工具潜伏上架，在二次热更新后强诱开启无障碍服务以自批权限并直接执行端侧自动转账（ATS）。

## 2. 端侧四阶段交互链

1. 攻击者将干净外壳伪装为PDF查看器、文件管理器或办公工具上架或通过钓鱼页分发，待安装后拉取恶意银行木马载荷 → 2. 启动引导页以“开启文档扫描/系统加速辅助”为由诱导用户开启无障碍服务与短信读取权限 → 3. 受害者打开手机银行瞬间，木马触发像素级高仿悬浮窗覆盖真实登录界面，同时在后台静默拦截并隐藏银行2FA短信OTP → 4. 攻击者综合凭据与实时OTP借助无障碍自动点击在受害者设备上完成隐蔽资金转出

## 3. 核心要点提炼

> 像素级登录悬浮窗（A5）+ 静默短信OTP隐藏（A4）+ 无障碍自动盗刷（A1）构成Anatsa/Ermac等全球主力Android银行木马的标准化杀伤闭环。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需在银行/支付App处于前台栈顶时严密监控第三方进程拉起的覆盖窗口与后台静默读取/标记已读金融类短信的行为；page-tagger与3B Agent应识别“文档/清理工具却索要无障碍与短信权限”的强功能背离特征并提前拦截。

## 5. 一手验证来源

- [Industry Attacks Surge, Mobile Malware Spreads: The ThreatLabz 2025 Mobile, IoT & OT Report - Zscaler](https://www.zscaler.com/blogs/security-research/industry-attacks-surge-mobile-malware-spreads-threatlabz-2025-mobile-iot-ot)
