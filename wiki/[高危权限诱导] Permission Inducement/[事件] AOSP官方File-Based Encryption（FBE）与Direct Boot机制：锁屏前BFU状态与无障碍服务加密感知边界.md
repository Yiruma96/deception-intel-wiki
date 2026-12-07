# [事件] AOSP官方File-Based Encryption（FBE）与Direct Boot机制：锁屏前BFU状态与无障碍服务加密感知边界

- **追踪批次**：`Hop-157A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：AOSP官方文档File-based encryption（2026-12-01更新）明确Android 10+强制FBE与Direct Boot（直接启动）机制，界定了首次解锁前（BFU）仅允许加密感知应用（闹钟、紧急拨号、无障碍服务）访问设备加密存储（DE）而隔离凭据加密存储（CE）的安全边界，为识别恶意无障碍木马借Direct Boot自启滞留与诱导重启后抢先拉起界面提供原生对照基线。

## 1. 机制与诱骗面综述

依据AOSP官方《File-based encryption》规范（2026-12-01更新）：所有出厂搭载Android 10及以上的设备均强制启用基于文件的加密（FBE），不同文件使用独立密钥加密并支持Direct Boot直接启动模式，使设备开机即可进入锁屏界面。在用户完成首次解锁（Before First Unlock, BFU）之前，系统仅开放设备保护存储（Device-Protected Storage, DE），严格封锁包含用户敏感数据与令牌的凭据保护存储（Credential-Protected Storage, CE）；只有显式声明`android:directBootAware="true"`的加密感知组件（如闹钟、无障碍服务、紧急拨号器）才能在BFU阶段运行。在野Android无障碍远控木马常滥用该特性：一方面声明`directBootAware`配合无障碍服务在设备重启后立即抢占前台并持续监听锁屏事件，另一方面通过伪造“系统安全加密更新需输入锁屏密码/重启验证”话术诱导用户尽快触发AFU（After First Unlock）解锁，从而解锁CE目录内的银行/社交会话凭据并启动静默劫持链。

## 2. 端侧四阶段交互链

1. 恶意无障碍或假安全工具APK在清单中为AccessibilityService与BootReceiver同时声明`directBootAware="true"`，并诱导用户开启无障碍服务以“保障系统加密与锁屏防盗” → 2. 设备重启进入BFU锁屏状态后，恶意服务立即在DE上下文中苏醒，绕过常规应用的AFU启动限制，持续轮询锁屏状态与前台窗口变更 → 3. 用户点亮屏幕后，恶意应用叠加仿系统加密进度条或“需验证锁屏密码以完成系统解密”诱导浮层，催促用户输入PIN/图案完成首次解锁并窃取锁屏凭证 → 4. 设备进入AFU状态且CE存储解密瞬间，恶意无障碍服务立即触发预设自动化点击脚本读取目标金融/IM应用数据并完成隐蔽转账

## 3. 核心要点提炼

> AOSP FBE与Direct Boot将BFU阶段运行权限严格收窄至加密感知组件，非系统级新装无障碍服务若同时声明`directBootAware`并紧随解锁事件弹出凭证验证浮层，即构成高置信度A1/A5复合诱骗指纹。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态清单扫描中对非系统白名单且同时申请`BIND_ACCESSIBILITY_SERVICE`与`directBootAware="true"`的APK重点加权；HSDR需在`ACTION_LOCKED_BOOT_COMPLETED`至`ACTION_USER_UNLOCKED`窗口期内监控第三方无障碍服务的异常弹窗与窗口焦点抢占；page-tagger与3B Agent应对任何以“系统解密/加密升级校验”为名索要锁屏PIN或重启验证的第三方UI页面直接判定高危拦截。

## 5. 一手验证来源

- [File-based encryption | Android Open Source Project](https://source.android.com/docs/security/features/encryption/file-based)
