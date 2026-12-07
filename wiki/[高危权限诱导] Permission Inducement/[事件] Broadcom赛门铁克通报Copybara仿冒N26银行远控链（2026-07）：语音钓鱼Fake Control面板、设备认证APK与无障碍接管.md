# [事件] Broadcom 赛门铁克通报 Copybara 仿冒 N26 银行远控链（2026-07）：语音钓鱼 `Fake Control` 面板、设备认证 APK 与无障碍接管

- **追踪批次**：`Hop-186A`
- **涉及地区**：欧洲（N26 零售银行移动端用户）
- **披露/更新时间**：2026-07-30
- **§0 准入自检**：符合 §0：完整还原冒充 N26 客服的语音钓鱼（Vishing）引导访问由 `Fake Control 1.0` 实时操控的仿冒登录页、套取凭据后推送伪装“设备认证文件”的恶意 APK、诱导授予过度无障碍权限部署 Copybara RAT 窃取动态 OTP 与发起未授权转账的全链。

## 1. 机制与诱骗面综述

2026 年 7 月 30 日，Broadcom（Symantec）援引 D3Lab 研究发布 Copybara Android 远控木马官方防护通告，揭示针对欧洲数字银行 N26 客户的语音钓鱼与实时控制台协同攻击链。攻击者冒充 N26 官方客服致电受害者，以“例行账户与设备认证”为由引导其打开由 `Fake Control 1.0` 面板实时掌控的仿冒品牌登录页；通话同步窃取登录凭据后，操作员即时向页面推送伪装为“设备认证文件”的恶意 APK，诱导安装并授权过度 `AccessibilityService` 权限以激活 Copybara RAT，继而实施击键记录、动态一次性验证码窃取、系统设置篡改与未授权资金转账。

## 2. 端侧四阶段交互链

1. **入口诱骗（冒充 N26 客服语音钓鱼 + `Fake Control 1.0`）**：诈骗分子致电受害者谎称需完成常规账户认证，在通话全程指引下将其导向 `Fake Control 1.0` 实时互动管理的仿冒 N26 登录页。
2. **实时输入监听与伪造“设备认证 APK”推送**：操作员在面板侧实时看到受害者输入的网银账密后，动态切换页面提示要求下载安装伪装成“设备认证文件”的恶意 APK。
3. **过度无障碍权限诱导（激活 Copybara RAT）**：应用安装启动后借认证校验话术诱骗用户授予 `AccessibilityService` 权限，正式部署具备全机操控能力的 Copybara 远控木马。
4. **OTP 窃取与真机未授权转账**：木马持续记录击键、拦截动态一次性验证码、篡改系统安全设置并直接在终端发起未授权银行资金转移。

## 3. 核心要点提炼

- **“语音通话 + `Fake Control 1.0` 实时面板 + 侧载 APK”三段强闭环**：人工客服全程在线消除受害者面对系统安装警告与无障碍弹窗时的犹豫。
- **“设备认证文件”伪装高度契合银行安全核验语境**：比传统通用软件诱饵更易促成高风险金融用户的侧载转化。
- **明确企业移动检出规则基线**：对应 Symantec `Android.Reputation.1`/`Android.Reputation.2`/`AppRisk:Generisk` 与 WebPulse 恶意域名封禁。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：拦截仿冒 N26 或银行“设备认证/安全证书”命名的侧载 APK，同步封堵 `Fake Control 1.0` 仿冒登录面板域名特征。
- **HSDR（高危行为动态审计）**：监测通话状态活跃期间（VOIP/蜂窝来电进行中）用户从浏览器侧载未知 APK 并紧随申请开启 `AccessibilityService` 的高危 TOAD 行为组合。
- **page-tagger（端侧界面意图分类）**：在浏览器侧识别仿冒银行登录页中突兀弹出的“下载设备认证文件完成验证”引导页，在端内拦截无障碍开启诱骗浮窗。
- **3B Agent（端侧多模态语义研判）**：结合“陌生来电通话中 + 浏览器访问非官方银行域名 + 要求安装设备认证 APK 并开无障碍”四重强欺诈特征，即刻弹出防语音钓鱼（Vishing）阻断警示。

## 5. 一手验证来源

- [Copybara Android malware spread via legitimate app impersonation - Broadcom Symantec](https://www.broadcom.com/support/security-center/protection-bulletin/copybara-android-malware-spread-via-legitimate-app-impersonation)
