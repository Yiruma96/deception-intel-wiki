# [事件] Rafel RAT 伪装社交与杀软界面诱授设备管理员并弹勒索锁屏

* **攻击类型**：仿冒主流应用侧载与高危权限诱导（设备管理员 / 通知监听 / 省电白名单）/ 移动端远控与勒索锁屏
* **活跃时间与地区**：2023 年 4 月至 2024 年 6 月（Check Point 2024 年 6 月披露，某被攻陷政府站点 C2 面板部署于 2024 年 5 月 18 日） · 全球约 120 起恶意活动，主要受害地区为美国、中国、印度尼西亚，并波及俄罗斯、罗马尼亚、巴基斯坦等多国；受害机型以三星、小米、Vivo、华为与 Google 设备为主，超 87% 运行已停止安全更新的旧版 Android（Android 11 占比最高，其次为 Android 8 与 5）
* **涉事软件与样本**：开源 Android 远控家族 `Rafel RAT`（亦被 APT-C-35 / DoNot Team 等团伙用于间谍行动）；仿冒 Instagram、WhatsApp、电商平台、杀毒软件及客服支持应用；代表性样本 SHA-256 包括 `d1f2ed3e379cde7375a001f967ce145a5bba23ca668685ac96907ba8a0d29320`、`442fbbb66efd3c21ba1c333ce8be02bb7ad057528c72bf1eb1e07903482211a9` 等；部分 C2 节点托管于免费站点及被攻陷站点（如 `districtjudiciarycharsadda.gov[.]pk`、`uni2phish[.]ru`、`zetalinks[.]tech` 等）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒主流应用的钓鱼投递与侧载诱导

* **行为序列与强迫交互**：
  1. 攻击者将开源 Rafel RAT 重新打包，伪装成 Instagram、WhatsApp、主流电商平台、杀毒软件或各类服务支持应用的图标与界面，面向目标开展钓鱼投放。
  2. 借助知名品牌信任度诱导受害者下载并侧载安装恶意 APK，部分活动甚至触及军事机构等高价值组织目标。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意应用假冒合法实体身份，伪装成 Instagram、WhatsApp、各类电商平台、杀毒软件及服务支持应用以博取信任并诱使用户安装。

#### 阶段 2：端内诱导授予省电白名单、通知监听与设备管理员权限

* **行为序列与强迫交互**：
  1. 恶意应用首次启动即引导用户授予关键权限，包括请求加入系统省电/应用优化白名单及主流手机厂商自启动列表（适配 POCO、小米、OPPO、Vivo、荣耀等），以确保后台保活。
  2. 依攻击者裁剪配置，诱导开启通知监听、设备管理员（DeviceAdmin）权限，或以最小化敏感权限策略静默申请短信、通话记录与通讯录权限以降低警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗话术。

![阶段 2 实景（报告原图）：Rafel RAT 开源构建功能清单（涵盖设备管理员权限、忽略电池优化白名单、绕过 PlayProtect、通知窃取与勒索锁屏等能力）](../../../../assets/report_screenshots/p1_perm/research-checkpoint-com-750d8543d0_3c2c9f23.png)

#### 阶段 3：伪装常驻通知静默监听与 2FA 验证码窃取

* **行为序列与强迫交互**：
  1. 激活后启动前台服务并展示具欺骗性标签的系统通知，掩护后台 `InternalService` 持续与基于 PHP/JSON 的 C2 面板通信。
  2. 向 C2 上报机型、系统版本、运营商、电量、Root 状态、内存与已安装应用列表，远程窃取通讯录、通话记录、实时位置与全部短信，并借助通知监听服务与 Discord 通道截获其他应用弹出的双因素认证（2FA/OTP）验证码以支撑账号接管。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段伪造通知栏逐字文案。

#### 阶段 4：情报筛选后的勒索锁屏、加密破坏与短信勒索

* **行为序列与强迫交互**：
  1. 在 Check Point 追踪的一起疑似伊朗背景团伙针对巴基斯坦受害者的实战案例中，操作员先拉取设备信息、应用列表、通话记录、通讯录与短信评估情报价值。
  2. 随后下发勒索指令序列：清空通话记录、执行文件加密（部分变体支持 AES 加密或路径文件擦除）、篡改桌面壁纸、强制锁屏并触发 20 秒持续震动警示。
  3. 操控受害设备发送包含阿拉伯语勒索内容的短信，指示受害者前往指定 Telegram 频道联系赎金事宜。
* **真实诱骗原话 / 界面文案**：

> **【锁屏与壁纸篡改文案】**
> * `"Loda Pakistan"`（针对巴基斯坦受害设备的挑衅性锁屏及壁纸展示文本）
>
> **【原文转述话术】**
> * 以阿拉伯语短信向受害者发送勒索通知，并提供指定 Telegram 频道作为后续赎金谈判入口。

#### 阶段 5：反撤权与防卸载锁死回环

* **行为序列与强迫交互**：
  1. 当已获取设备管理员权限的受害者察觉异常并尝试在系统设置中停用管理权限或卸载应用时，恶意组件立即截获撤权事件。
  2. 应用随即重置设备锁屏密码并强制锁定屏幕，阻断受害者手动清除恶意软件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **服务驻留与双通道外传架构**：应用组合前台伪装通知服务与后台远控服务，通过 HTTP(S) 轮询 C2 获取指令，同时支持利用 Discord API 发送新受害者上线提醒及实时转发截获的通知栏内容；部分变体集成语音播报（TTS）用于向受害者外放多语言消息。
* **设备管理员滥用与勒索模块**：依托 Android `DeviceAdmin` 机制拦截停用管理权限操作并立即改密锁屏；勒索变体内置基于预定义密钥的 AES 文件加密逻辑及指定目录文件擦除能力。
* **反分析与端侧防御要点**：实网样本常叠加字符串加密、加壳及 APK 结构篡改以干扰反编译工具分析；端侧防御应严格限制非可信来源安装包组合申请省电白名单、通知监听与设备管理员权限，拦截异常锁屏改密行为，并及时更新已停服的旧版 Android 系统。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Check Point Research: Rafel RAT Espionage to Ransomware](https://research.checkpoint.com/2024/rafel-rat-android-malware-from-espionage-to-ransomware-operations)
* 本地真实样本总库归档（SHA-256 `442fbbb66efd3c21ba1c333ce8be02bb7ad057528c72bf1eb1e07903482211a9`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_442fbbb66efd3c21ba1c333ce8be02bb7ad057528c72bf1eb1e07903482211a9.zip`；静态特征：BIND_DEVICE_ADMIN, BIND_NOTIFICATION_LISTENER_SERVICE, READ_SMS, SEND_SMS, READ_CONTACTS, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS
* 本地真实样本总库归档（SHA-256 `d1f2ed3e379cde7375a001f967ce145a5bba23ca668685ac96907ba8a0d29320`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_d1f2ed3e379cde7375a001f967ce145a5bba23ca668685ac96907ba8a0d29320.zip`；静态特征：BIND_DEVICE_ADMIN, BIND_NOTIFICATION_LISTENER_SERVICE, READ_SMS, SEND_SMS, READ_CONTACTS, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS
