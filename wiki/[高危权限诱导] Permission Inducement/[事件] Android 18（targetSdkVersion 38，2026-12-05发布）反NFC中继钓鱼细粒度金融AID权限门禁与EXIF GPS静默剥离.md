# [事件] Android 18（targetSdkVersion 38，2026-12-05发布）反NFC中继钓鱼细粒度金融AID权限门禁与EXIF GPS静默剥离

- **追踪批次**：`Hop-153A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：2026年12月5日最新发布的Android 18官方新特性与变更文档正式落地“NFC钓鱼攻击防护”：针对广泛滥用Android设备在POS与ATM拦截重放非接触式银行卡的NFC中继钓鱼，将金融应用ID（AID）从通用NFC权限拆分至两个专用细粒度权限门禁，并默认对未显式传参的MediaStore相册读取静默剥离EXIF GPS坐标。

## 1. 机制与诱骗面综述

Android Developers于2026年12月5日发布的《Android 18 新功能与行为变更（targetSdkVersion 38）》首次从操作系统权限架构层重拳反击2024–2026年全球肆虐的NFC中继钓鱼盗刷（如NGate、SuperCard X、GhostTap等诱骗受害者下载假银行App并贴卡盗刷的恶意软件）：平台不再将全部NFC通信统一归入宽松的android.permission.NFC，而是针对金融支付类Application ID（AID）引入细粒度权限门禁，将金融交易访问独立拆分为两个专用权限（含面向HCE支付服务的独立门禁）；同步强化相册隐私，目标为Android 18+的应用若仅持ACCESS_MEDIA_LOCATION而未显式传递MediaStore.EXTRA_REQUEST_LOCATION_METADATA_ACCESS，将默认静默收到已剥离EXIF GPS坐标的媒体文件。

## 2. 端侧四阶段交互链

1. 此前NGate/GhostTap等NFC中继木马只需声明普通级android.permission.NFC（安装即自动授予、无运行时弹窗），即可在诱导受害者贴靠银行卡瞬间读取金融AID并借HCE中继盗刷 → 2. Android 18将金融AID交互从通用NFC权限剥离并增设专用细粒度权限门禁，彻底终结“普通NFC权限无感通杀金融卡AID”的历史漏洞 → 3. 攻击者被迫要么尝试诱导用户授予额外金融NFC角色/权限，要么回退至传统屏幕共享与无障碍控屏转账 → 4. 端侧SG应立即跟进Android 18新金融NFC权限静态检测规则，对非官方银行/钱包侧载APK申请金融AID权限直接高危拦截

## 3. 核心要点提炼

> Android 18（2026年12月5日发布）针对POS与ATM非接触式NFC中继钓鱼拆分金融AID专用权限门禁，终结通用NFC权限无感拦截银行卡的历史。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应第一时间适配Android 18金融NFC/HCE专用权限审计规则，严禁非官方金融签名应用申请金融AID交互权限，并拦截诱导贴卡验证界面。

## 5. 一手验证来源

- [新機能と動作の変更 (Android 18) - Android Developers](https://developer.android.com/about/versions/18/features-and-changes?hl=ja)
