# [事件] Catelites木马伪装系统应用骗取设备管理员后自隐并在桌面生成Gmail与Play及Chrome假快捷图标诱导盗卡案

* **攻击类型**：Android 银行木马 / 设备管理器（Device Admin）权限诱导 + 桌面高仿快捷图标（Mirror Icons）与不可清除通知诱导 + HTML 覆盖层钓鱼窃卡
* **活跃时间与地区**：2017 年 12 月由 Avast 威胁实验室与 SfyLabs 联合披露（前序关联 CronBot 团伙于 2017 年 5 月在俄罗斯被捕 20 人） · 俄语区与欧美全球 · CronBot 前案累计超 100 万台设备安装、盗窃逾 90 万美元；Catelites 活动期间每周观测到 1–2 个伪装应用投放，2017 年 12 月 8 日单一僵尸网络（C&C `195.54.163.91`）在不到一个月内即控制 8,553 台受感染设备（Bots），针对全球逾 2,200 家金融机构
* **涉事软件与样本**：恶意家族 `Catelites Bot`（疑似关联 `Cron` 网络犯罪团伙）；伪装桌面名称 `System Application`；桌面克隆图标冒充 `Gmail`、`Google Play`、`Chrome`；仿冒银行示例含 `Airbank` 等逾 2,200 家金融应用；C&C 服务器 `195.54.163.91`；高危权限 `Device Admin`（含 `Wipe Data` 擦除数据、`Lock the device` 锁机、`Force a new unlock password` 强制重设解锁密码）、短信/彩信拦截与读取、联系人读取、静默静音；已披露 9 个样本包名与 SHA-256 哈希（详见下文逆向与特征节）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方商店与恶意广告分发伪装 APK

* **行为序列与强迫交互**：
  1. 攻击者通过非官方第三方应用商店、恶意广告（Malvertisements）或钓鱼网站诱导 Android 用户下载并安装恶意 APK（每周约更换 1–2 个伪装投放包）。
  2. 应用安装完成后，在用户桌面生成一个绿色盾牌勾选图标、名称伪装为系统组件的 `"System Application"` 入口，降低用户警惕。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装应用名称】**
> * `"System Application"`（系统应用）

![阶段 1 实景（报告原图）：Android 桌面红圈标出伪装为绿色盾牌图标的 System Application 恶意应用](../../../../assets/report_screenshots/p1_perm/blog-avast-com-f2f1710fd0_6479a5ea.png)

#### 阶段 2：点击启动即诱导激活设备管理员并自隐静音

* **行为序列与强迫交互**：
  1. 受害者点击桌面 `"System Application"` 图标后，恶意应用立即弹出系统级设备管理员（Device Admin）授权请求，索取持久化驻留以及擦除数据（Wipe Data）、锁定设备（Lock the device）与强制更改锁屏密码（Force a new unlock password）权限；若未获批则持续弹窗纠缠请求。
  2. 一旦用户点击批准，木马立刻将 `"System Application"` 主图标从桌面启动器（Launcher）中隐藏，同时调用系统音频接口将手机铃声（Ringer）与媒体流音量强制设为静音，防止后续银行验证短信提示音惊动受害者。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段设备管理员弹窗的具体自定义引导文字（以系统级 Device Admin 授权框形式持续索权）。

#### 阶段 3：投放三大 Google 镜像假图标与不可清除通知诱导

* **行为序列与强迫交互**：
  1. 隐藏自身后，Catelites 在受害者手机主屏幕投放三个高度仿冒常见可信应用的镜像快捷图标（Mirror Icons）：`Gmail`、`Google Play` 与 `Chrome`。
  2. 同时在系统通知栏常驻一条无法被用户滑动清除（non-removable）的异常登录通知，催促用户点击处理。
* **真实诱骗原话 / 界面文案**：

> **【桌面克隆图标与常驻通知诱饵】**
> * 克隆图标名称：`"Gmail"`、`"Google Play"`、`"Chrome"`
> * 原文转述常驻通知文案：木马在通知栏生成不可移除的虚假 `"Google Play Store"` 账号登录（`"sign-in"`）提示通知，诱导受害者点击进入验证流程。

#### 阶段 4：不可关闭信用卡绑卡窗与 2,200 家银行覆盖层窃密

* **行为序列与强迫交互**：
  1. 当受害者点击桌面任一镜像假图标或不可清除的 `"Google Play Store"` 通知时，木马即在屏幕前景拉起一个无法正常退出的 HTML 仿冒覆盖层（Fake Overlay），要求输入信用卡卡号等敏感支付信息——受害者若不填写卡号则窗口持续滞留屏幕，使其误以为必须完成认证方可恢复正常使用。
  2. 当受害者打开设备上已安装的真实手机银行应用时，Catelites 通过读取当前运行任务列表识别目标应用，从云端动态拉取 Google Play 商店中对应银行的官方图标与应用名称，生成以假乱真的 HTML 登录与绑卡覆盖层（覆盖全球 2,200 余家金融机构，如 Airbank 示例），同步诱骗输入网银账号密码与信用卡详情，并由后台静默拦截全部收发短信与彩信（包含银行 2FA 动态验证码）回传 C&C。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（覆盖层诱导内容）】**
> * 报告披露，点击伪装 `"Google Play Store"` 通知或镜像图标后，假界面即要求输入信用卡号（`"asks for your credit card number"`）并锁定界面阻止退出；在真实银行应用启动时，动态匹配对应银行 Logo 与名称诱导输入网银登录凭据及信用卡信息。

---

### 真实样本静态逆向与代码对抗特征

* **已披露能力与反分析/对抗机制**（来自 Avast Threat Labs 逆向分析）：
  * **持久化与防卸载**：索取 `Device Admin` 特权（`Wipe Data`、`Lock the device`、`Force a new unlock password`），隐藏 Launcher 主入口图标。
  * **静默通信与监听**：将 `ringer` 与 `stream` 音量强制静音（suppress SMS notifications）；截获全部收发 SMS 与 SMS/MMS 会话；读取运行任务列表、手机号、IMSI、设备型号、Android 版本、已安装应用列表及通讯录号码。
  * **文件加密模块**：样本内含针对大量文件扩展名进行 AES 加密并重命名为原文件名加 `.cat` 后缀的功能代码。
  * **C&C 与动态注入面板**：C&C 地址 `195.54.163.91`，后台面板架构与 Cron 团伙案极度相似，支持直接热调整通用 HTML 覆盖层（inject）以适配 2,200 余家银行模板。

* **已披露 IoC 清单（SHA-256 与随机词组拼接包名）**：
  * `0e741a21228f4f7ffdbb891524f3a246b60bee287965a74fe15009127f6de280` — `net.feeteyemountain.houseracerlangtree`
  * `14c7e547cb8dc8f5d629725fdbdd2e8c33693dd407b2f36cd03c613e59af2cc7` — `net.friendsuperanswerland.foodfootmonth`
  * `efe6d86d7482fbcb5b1e7e12e22c2b086e4ec988939ebdffc9d363413e5a3326` — `net.windclockmailsentence.doorpageperson`
  * `bf6a4b8c24cd4cf233137dcee735bc33849d34e659ec2fa5e0fa9b425fee9b4e` — `net.bodywooddoodle.mountainfriendeast`
  * `e174dd174c5e21daa86064562aaf274d3f6fe84f4a3970beed48c02c3b605d58` — `net.songtablepicture.nightrocksciencemen`
  * `b81e0b6fe123b8d4cf7d99c20de1c694360d146bf80d9490b1b0325a00bf7f5a` — `net.manmothersouth.manbooksoundangry`
  * `0c50311ee3e30fe5be1b863db1b60b32bc9afa8d4264b852a836220751c7e3b2` — `net.herfarmsunhead.angryspacefile`
  * `d8452b39b1962239e9dbe12e8a9d8d0ee098b9c8de8a8d55b5a95b67b552102f` — `net.homeclasswindwater.daymaildayeye`
  * `53dc796e2e77689b115701a92ad2bdaeb0c7a4e87bc9e9a0bbeda057b77e22ee` — `net.productmotherfire.sentencerockdeveloper`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Version of Mobile Malware Catelites Targets 2,200 Financial Institutions via Mirror Icons - Avast Blog](https://blog.avast.com/new-version-of-mobile-malware-catelites-possibly-linked-to-cron-cyber-gang)
  * [Catelites Bot Disguised as System Application Creates Fake Google Icons on Homescreen](https://blog.avast.com/consumers-beware-new-malware-catelites-bot-could-be-targeting-your-banking-apps)
