# [事件] AOSP官方锁屏速率限制规范（2026-12更新）：Android 16 QPR2与Android 17强化LSKF退避限流、恢复短链与Weaver重复猜错反馈

- **追踪批次**：`Hop-160A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：AOSP官方文档Rate-limiting（2026-12-01更新）披露Android 16 QPR2+与Android 17大幅收紧锁屏LSKF硬件防爆破退避策略，并新增人性化倒计时提示、g.co/android/unlock恢复短链与Weaver重复错误独立反馈，为端侧甄别伪造“锁屏已锁定，请点下方链接/输密码解锁”钓鱼界面提供原生UI对照基准。

## 1. 机制与诱骗面综述

依据AOSP官方《Rate-limiting》规范（2026-12-01更新）：针对4位或6位低熵锁屏PIN的暴力破解风险，Android 16 QPR2+及Android 17在TEE/SE层全面升级了默认LSKF速率限制策略。由于更严苛的锁定退避可能带来更长等待时间，Android 17同步改进了锁屏原生反馈体验：（1）超时满1分钟时以更直观单位呈现（如“Try again in 30 minutes”而非“1800 seconds”）；（2）展示可配置的官方恢复短链（默认`g.co/android/unlock`）引导用户通过另一设备恢复；（3）在搭载Weaver的设备上对重复输入同一错误密码给出专属提示。在野锁屏勒索软件与凭证钓鱼木马常仿造“设备已因多次尝试被锁定，请点击链接验证或重输主密码立即解锁”的假锁定页诱导受害者交出账号或支付赎金，对照原生限流UI即可迅速识破。

## 2. 端侧四阶段交互链

1. 恶意锁屏勒索或银行钓鱼App在获取悬浮窗或无障碍权限后，全屏覆盖伪造的“系统安全锁定：尝试次数过多，账户已冻结”界面 → 2. 假界面刻意展示恐吓性短倒计时与非官方“立即申诉解锁”按钮/仿冒恢复链接，催促用户输入真实锁屏PIN与云账号密码 → 3. 受害者误以为触发了系统硬件限流锁死，按假页面指引提交真实设备PIN、Google/厂商云账号甚至转账解冻费 → 4. 攻击者拿到明文PIN与云账号后彻底接管设备与关联金融服务

## 3. 核心要点提炼

> Android 17原生锁屏限流仅在真实SystemUI中展示标准时间格式与官方恢复短链（默认`g.co/android/unlock`），任何第三方窗口内嵌“立即输密码/付款解除锁屏冻结”均属假锁屏诱骗。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应拦截非SystemUI进程绘制的仿“设备已锁定/请30分钟后重试/输入密码解除锁定”全屏覆盖界面；page-tagger与3B Agent需校验锁屏恢复链接是否指向非官方钓鱼域名，并在检测到伪锁屏勒索浮层时直接强杀恶意宿主进程。

## 5. 一手验证来源

- [Rate-limiting | Security - Android Open Source Project](https://source.android.com/docs/security/features/authentication/rate-limiting)
