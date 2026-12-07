# [事件] MITRE ATT&CK Android短信内容提供者窃密规范（T1636.004，2026-05更新）：覆盖AbstractEmu、Cerberus、Chameleon与Crocodilus批量窃取2FA短信链

- **追踪批次**：`Hop-164A`
- **涉及地区**：全球
- **披露/更新时间**：2026-05
- **§0 准入自检**：MITRE ATT&CK 2026-05-12更新移动子技术规范T1636.004（Protected User Data: SMS Messages）汇总AbstractEmu、Cerberus、Chameleon、Crocodilus、Bread与SpyAgent等家族滥用Android SMS Content Provider批量收割历史与实时2FA短信验证码及实施运营商计费欺诈的A4诱权路径。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Protected User Data: SMS Messages (T1636.004)》（2026年5月12日更新）：不同于iOS不向第三方提供标准短信读取API，Android应用一旦骗取`READ_SMS`/`RECEIVE_SMS`权限（或借无障碍/默认短信角色间接绕过），即可通过系统SMS Content Provider全量遍历历史短信与实时拦截新收短信。规范覆盖的在野样本谱系（AbstractEmu、Asacub、Bread/Joker、Cerberus、Chameleon、Crocodilus、StrongPity、SpyAgent等）广泛以“自动填充验证码提升体验”“快递通知同步”“免密快捷登录”等看似无害的界面话术诱导用户点击允许短信权限，随即精准筛选银行2FA一次性验证码与运营商扣费确认码回传攻击者。

## 2. 端侧四阶段交互链

1. 伪装为快递查询、优惠券、账单提醒或仿冒金融工具的恶意App启动后弹出“允许自动读取短信以帮您快捷识别快递单号/验证码”诱导页 → 2. 受害者顺手点击系统`READ_SMS`/`RECEIVE_SMS`允许按钮 → 3. 恶意进程立即查询SMS Content Provider打包历史财务与验证短信，并注册实时监听截获新到的2FA验证码与运营商订阅确认短信 → 4. 攻击者利用截获的OTP迅速完成异地登录、盗刷转账或静默扣费订阅

## 3. 核心要点提炼

> 以“自动识取快递/快捷填充验证码”为由诱导开放Android SMS Content Provider，仍是攻破短信2FA与运营商计费防线最直接的A4诱权入口。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态检测中对非官方通讯/金融类App申请`READ_SMS`/`RECEIVE_SMS`（而非受限的SMS Retriever API）直接标高危；HSDR需拦截新装侧载应用在获权瞬间全量读取SMS Content Provider并外传含6位数字OTP文本的行为；3B Agent应对索要短信权限的非短信App触发强提醒。

## 5. 一手验证来源

- [Protected User Data: SMS Messages, Sub-technique T1636.004 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1636/004/)
