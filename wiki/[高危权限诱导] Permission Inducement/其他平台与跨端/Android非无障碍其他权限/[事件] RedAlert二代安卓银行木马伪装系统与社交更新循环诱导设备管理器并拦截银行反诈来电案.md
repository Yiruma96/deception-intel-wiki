# [事件] RedAlert二代安卓银行木马伪装系统与社交更新循环诱导设备管理器并拦截银行反诈来电案

* **攻击类型**：高危权限诱导 / Android 银行木马覆盖层钓鱼、设备管理器防卸载驻留与反诈来电阻断
* **活跃时间与地区**：2016 年 5 月（Zscaler 披露社交覆盖关联前驱样本）至 2017 年 9 月（ThreatFabric 披露 Red Alert 2.0） · 欧洲、美洲、澳洲、印度与俄语区等全球多地 · Red Alert 2.0 瞄准逾 60 款银行与社交应用（ThreatFabric 披露 18 个代表性样本）
* **涉事软件与样本**：恶意家族 `Red Alert 2.0`（从零编写客户端与 C2 面板）及关联 Sberbank 仿冒安卓银行木马；伪装应用名包括 `Update Flash Player`、`Android Update`、`WhatsApp`、`Update WhatsApp`、`Viber`、`Update Google Market`、`ebookreader` 及仿冒 Sberbank 在线银行；代表性包名包括 `com.aox.exsoft`、`com.patixof.dxtrix`、`com.acronic`、`com.glsoftwre.fmc`、`com.kmc.prod`、`com.clx.rms`、`com.excellentsft.xss`；目标涵盖多国主流手机银行及 Instagram、WhatsApp、Google Play 等应用；高危权限涉及设备管理器（Device Administrator）、悬浮窗、默认短信及通话管理。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方伪装分发与安装诱导

* **行为序列与强迫交互**：
  1. Red Alert 2.0 通过第三方渠道将木马伪装为系统更新（`Android Update`）、播放器更新（`Update Flash Player`）或热门社交工具（`WhatsApp`、`Viber`）诱导下载安装。
  2. Zscaler 披露的关联安卓银行木马则高仿俄罗斯储蓄银行（Sberbank）官方图标与外观诱导侧载安装，使受害者难以与官方商店版本区分。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：设备管理器与核心控制权限诱导

* **行为序列与强迫交互**：
  1. 样本安装启动后主动弹出设备管理器激活请求，并可响应 C2 指令申请设为默认短信应用及启用悬浮窗叠加权限，以获取系统级驻留与界面劫持能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：前台应用轮询与高仿覆盖层凭据收割

* **行为序列与强迫交互**：
  1. Red Alert 2.0 定期轮询当前前台应用，命中服务端下发列表中的 60 余款银行或社交应用后立即叠加 HTML 钓鱼登录层；用户提交账号密码后页面跳转至报错界面，同时凭据已外传至 C2。
  2. Zscaler 分析的关联样本除覆盖 Sberbank、VTB 24 与 Google Play 外，还在用户打开正版 WhatsApp 时从 C2 动态拉取覆盖页面，以新功能验证为名套取身份与支付信息；得手后弹出技术故障致歉页面并自行退出以掩饰异常。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 针对正版 WhatsApp 的覆盖界面宣称平台新推出了加密功能（`"Encryption functionality"`），要求用户完成身份认证并填写支付信息后方可继续使用。
> * 受害者在假冒银行登录界面提交凭据后，恶意应用展示技术故障报错与致歉提示页并关闭窗口，借此掩盖凭据已被窃取的事实。

#### 阶段 4：短信验证码拦截与银行反诈来电阻断

* **行为序列与强迫交互**：
  1. 木马按 C2 指令执行短信拦截、短信发送、通讯录与通话记录采集及 USSD 指令调用，协助攻击者绕过基于短信的一次性密码（OTP）校验；关联样本还具备通过 `MeSystem` 类拨打指定号码（含高费率或国际号码）及上报来电时长与号码的能力。
  2. Red Alert 2.0 专门内置银行来电拦截与记录模块，自动阻断银行反欺诈风控部门拨打给受害者的异常交易核实来电，削弱金融机构电话人工核验机制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：防撤权锁屏驻留与备用 C2 容灾

* **行为序列与强迫交互**：
  1. Zscaler 披露的关联变种注册专门的广播接收器，每当受害者试图取消木马的设备管理器权限以卸载应用时，立即将设备锁屏数秒，阻断正常卸载流程并迫使用户恢复出厂设置。
  2. Red Alert 2.0 在硬编码主 C2 失联时，利用内置盐值与当前日期生成特定 Twitter 账号标识并访问对应页面解析备用 C2 地址，防止肉鸡失联。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **从零构建与服务端隐藏目标列表**：Red Alert 2.0 未沿用旧银行木马泄露源码，且将覆盖攻击目标清单保留在 C2 服务端而不直接全量下发本地，增加了静态提取攻击面清单的难度。
* **高版本安卓前台探测与模块化远控**：在 Android 5.0 及以上系统采用区别于早期银行木马的 Android toolbox 方式轮询顶层应用；客户端提供涵盖短信拦截控制、默认短信切换、设备管理器激活、通话/通讯录/短信列表采集、应用拉起、来电阻断、USSD 发送及通知推送的模块化远控指令集。
* **社交平台容灾与组件持久化**：Red Alert 2.0 首次在安卓银行木马中引入基于日期与 `strings.xml` 盐值计算的 Twitter 备用 C2 寻址机制；关联样本则结合 Android WebView 动态解析 C2 返回的脚本指令，并配合广播接收器实现撤销管理员权限时的瞬时锁屏对抗。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: New Android trojan targeting over 60 banks and social apps](https://www.threatfabric.com/blogs/new_android_trojan_targeting_over_60_banks_and_social_apps)
  * [Zscaler ThreatLabZ: Android Banker malware goes social](https://www.zscaler.com/blogs/security-research/android-banker-malware-goes-social)
