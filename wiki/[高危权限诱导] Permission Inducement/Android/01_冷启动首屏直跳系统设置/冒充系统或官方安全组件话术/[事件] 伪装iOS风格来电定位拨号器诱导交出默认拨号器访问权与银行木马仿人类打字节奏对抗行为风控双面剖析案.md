# [事件] 伪装iOS风格来电定位拨号器诱导交出默认拨号器访问权与银行木马仿人类打字节奏对抗行为风控双面剖析案

* **攻击类型**：高危权限诱导（默认拨号器角色诱导与无障碍设备接管 DTO） / 拟人化行为风控规避
* **活跃时间与地区**：2024 年 3 月 – 2026 年 9 月 · 全球（Google Play 涉事定位拨号器开发者归属印度，下载量 1K+；Herodotus 活跃于意大利、巴西并针对美国金融机构预置覆盖页；Coretax 主题木马活跃于印度尼西亚；Gigabud/Vwork 变体瞄准巴西、哥伦比亚、墨西哥）
* **涉事软件与样本**：
  * 过度索权定位拨号器：`Live Phone Tracker With Number`（包名 `com.bittoo.callerposition`，开发者 `Mini Empire` / `Bittoo`，联系邮箱 `callerposition@gmail.com`）
  * 银行木马家族与组件：`Herodotus`、`Coretax` 主题安卓远程访问木马、`Gigabud` 及其配套克隆应用 `Vwork`
  * 核心涉敏权限与能力：默认拨号器角色（`Default Dialer`）、通讯录/通话记录/GPS 位置、安卓无障碍服务（Accessibility Service）、屏幕镜像、悬浮窗覆盖（Overlay）、工作资料（Android Work Profile）克隆

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：功能伪装与商店页引流

* **行为序列与强迫交互**：
  1. **定位美化类应用引流**：`Live Phone Tracker With Number` 在 Google Play 上以免费“号码实时 GPS 定位”“查找亲友与丢失设备”“高仿 iOS 拨号与来电界面”为卖点，吸引用户安装。
  2. **银行木马前期投递**：以 `Coretax` 税务等热门主题伪装应用或重打包金融应用诱骗受害者安装，为后续设备接管建立入口。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店页功能宣传文案】**
> * `"Phone number tracker is a very good mobile number locator free app for location tracking. Mobile number location app helps you to find locations of any smart device on google maps."`（号码追踪器是一款非常实用的免费手机号码定位应用，可帮你在谷歌地图上查找任意智能设备的位置。）
> * `"Enjoy the elegance and simplicity of an iOS-style dialer on your android device."`（在你的安卓设备上享受优雅简洁的 iOS 风格拨号器。）
> * `"Same sleek design and intuitive interface like IOS. you can now make and receive calls like you're using an actual iPhone."`（拥有与 iOS 同样流畅的设计与直观界面，让你像使用真 iPhone 一样拨打和接听电话。）
>
> **【应用内免责声称文案】**
> * `"DISCLAIMER : This App does not present themselves as a spying or secret surveillance and does not contains Viruses, malware, Trojan horses, spyware or any other malicious software"`（免责声明：本应用并非间谍或秘密监控工具，不包含病毒、恶意软件、木马、间谍软件或其他恶意程序。）

#### 阶段 2：账号注册与高危角色/无障碍权限诱导

* **行为序列与强迫交互**：
  1. **注册信息采集与默认拨号角色切换**：定位拨号器在商店指引中要求用户安装后填写姓名、照片与手机号完成注册，并借“使用 iOS 风格通话屏、管理通话记录与通讯录集成”诱导授予默认拨号器、通讯录及定位权限。
  2. **无障碍服务授权**：`Herodotus` 与 `Coretax` 主题银行木马在端内诱导受害者开启安卓无障碍服务（Accessibility Service），以获得跨应用界面读取与模拟点击能力。
* **真实诱骗原话 / 界面文案**：

> **【商店页操作引导步骤】**
> * `"1. Install the phone number tracker app / 2. Create your new account Fill in your information such as name, pictures, phone number / 3. Enter your registration information / 4. Use the application like this if you want to see the location of user phone"`（1. 安装号码追踪应用；2. 创建新账号并填写姓名、照片、手机号等信息；3. 输入注册信息；4. 按此使用即可查看目标手机位置。）

#### 阶段 3：设备接管、拟人化输入规避与会话隔离对抗

* **行为序列与强迫交互**：
  1. **拟人化打字节奏对抗（Herodotus）**：木马不触发系统软键盘，而是通过无障碍服务向银行应用输入框逐字写入内容，并在字符间插入 0.3 至 3 秒的随机停顿，刻意伪装成人类打字速度以绕过仅依赖输入时序识别机器操作的反欺诈检测。
  2. **黑屏掩护与重打包拆盾（Coretax 主题木马）**：运营者同步镜像受害者屏幕，利用无障碍服务窃取凭据、叠加虚假覆盖层并模拟点击发起转账，操作期间将受害者屏幕置黑伪装关机；部分重打包银行应用样本在攻击前已剥离原有的无障碍与屏幕镜像防护。
  3. **工作资料克隆解耦（Gigabud + Vwork）**：攻击者部署辅助应用 `Vwork`，将银行应用克隆至安卓工作资料中发起欺诈交易，使银行侧将其视为全新设备会话，切断交易与主空间已检出恶意软件的关联。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

![阶段 3 实景（报告原图）：同一笔“已识别设备登录+新增收款人”银行操作在有无应用内输入异常信号时的风控评估分流示意图](../../../../assets/report_screenshots/p1_perm/promon-io-c56b5566b4_9a679915.png)

#### 阶段 4：隐私外传与低感知资金盗刷收割

* **行为序列与强迫交互**：
  1. **设备与应用标识流转**：定位拨号器在 Play 数据安全声明中标注会将应用性能信息与设备 ID 等数据共享给第三方且数据不可删除，借默认拨号与定位场景持续留存设备与通信上下文。
  2. **本机可信会话内盗刷**：银行木马直接在受害者本人手机的已认证会话中新增收款人并完成转账，使传统身份、设备与交易规则均呈现“正常”特征；防御侧需将应用内运行时威胁信号（检测篡改、无障碍注入与覆盖）与身份、行为风控融合评估。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：身份与设备、行为与交易、应用内威胁信号三源融合的移动反欺诈风控模型](../../../../assets/report_screenshots/p1_perm/promon-io-c56b5566b4_516f9ff0.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mobile Fraud Detection: When Android Banking Malware Types Like a Human to Evade Behavioral Checks - Promon](https://promon.io/security-news/mobile-fraud-detection-when-banking-malware-types-like-a-human)
  * [Default Dialer Access Inducement Pattern in 'iOS Dialer & Mobile Number Tracker' Utility Apps - Google Play](https://play.google.com/store/apps/details?id=com.bittoo.callerposition)
