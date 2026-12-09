# [事件] TapTrap自定义窗口过渡动画视觉劫持：诱骗用户双点盲授NotificationListenerService与设备管理员权限实证案

* **攻击类型**：高危权限诱导 · 零权限动画驱动点击劫持（Animation-Driven Tapjacking，涵盖通知监听权双点盲授、设备管理员激活及 Web Custom Tabs 权限绕过）
* **活跃时间与地区**：2024 年 10 月披露至 2025 年 8 月 USENIX Security 25 发表 · 全球（维也纳工业大学 TU Wien 与拜罗伊特大学研究团队提出；实证覆盖至 Android 15，基于 2024 年 12 月至 2025 年 1 月抓取的 99,705 款 Google Play 应用大规模评测显示 **76.3%** 即 76,035 款应用受影响、未发现在野滥用，另发现 61 个动画可绕过 3 秒上限；10 款主流移动浏览器中有 8 款受影响，Chrome 135 分配 `CVE-2025-3067` 并授予 1 万美元赏金，Firefox 136 分配 `CVE-2025-1939`；20 人用户实验显示全部受试者至少漏检一种攻击变体）
* **涉事软件与样本**：受影响组件涵盖 Android 运行时权限弹窗、`NOTIFICATION_LISTENER_DETAIL_SETTINGS`（`BIND_NOTIFICATION_LISTENER_SERVICE`）、`DeviceAdminAdd`（`BIND_DEVICE_ADMIN`）、8 款支持 Custom Tabs 的移动浏览器（Chrome v130、Samsung Internet v26、Firefox v131、Edge v130、Yandex v128、Naver Whale v3.5、Coc Coc v133、Brave v130）及 76,035 款第三方应用；用户实验载体验证 App 为 `KillTheBugs`（Pixel 6a / Android 15）；未披露在野恶意样本哈希或 C2

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：零权限诱饵应用安装与前景互动铺垫

* **行为序列与强迫交互**：
  1. 恶意应用通过常规商店渠道安装，无需声明任何系统权限（尤其无需 `SYSTEM_ALERT_WINDOW` 悬浮窗权限），仅需设备保持默认的系统动画开启状态。
  2. 应用在前台呈现看似无害的常规界面或休闲游戏（如实验设计中的打虫子游戏 `KillTheBugs` 或引导按钮），诱导用户在指定位置执行单次或连续点击。
* **真实诱骗原话 / 界面文案**：

> **【概念验证与示意诱饵按钮文案】**
> * `"Next"`（下一步）
> * `"Start"`（开始）
> * `"Click here"`（点击此处）

#### 阶段 2：同任务栈隐形过渡动画注入与目标界面错位

* **行为序列与强迫交互**：
  1. 恶意 Activity 在同一任务栈内拉起敏感系统页面（如通知监听设置页、设备管理员激活页、运行时权限窗或浏览器 Custom Tab），同时为其指定低不透明度并可叠加缩放与位移的自定义进入补间动画。
  2. 动画播放期间，目标系统页面位于任务栈顶层并承接全部触控事件，但视觉上近乎不可见，用户眼里看到的仍是下方的诱饵界面，导致感知与实际交互对象完全错位。
  3. 借助 Android 动画时长限制中的越界实现缺陷，单次隐形攻击窗口可由原本的 3 秒翻倍延长至 6 秒；若窗口内未完成点击，应用还可重复触发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：双点盲授通知监听权与设备管理员激活

* **行为序列与强迫交互**：
  1. **通知监听双步盲授**：授予 `BIND_NOTIFICATION_LISTENER_SERVICE` 需依次完成“开启开关”与“确认风险警告”两步点击。恶意应用通过预测点击时机或借助加速度计/陀螺仪等传感器侧信道感知首击，再通过监听 `NotificationListenerService.onBind` 回调确认第二次授权完成。
  2. **设备管理员与运行时权限隐藏收尾**：拉起 `DeviceAdminAdd` 或运行时权限框后，应用依托生命周期回调（如 `onResume`）感知用户误点，并在动画结束前重新拉起自身将系统页压入后台；针对设备管理员授权后退场动画可能短暂闪现的破绽，应用在获权瞬间主动锁屏，在 20 人实验中使部分受试者误以为应用崩溃。
  3. **隐私指示器遮掩**：在 `KillTheBugs` 相机权限测试关卡中，应用将背景色匹配系统绿色隐私圆点并在前置摄像头挖孔外围绘制黑环掩盖脉冲提示；未告知安全风险时，仅 21% 受试者注意到状态栏相机图标，0% 察觉定位权限窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：敏感凭据窃取、持久 Web 越权与整机擦除

* **行为序列与强迫交互**：
  1. 获取通知监听权后，恶意应用可静默读取、回复并操控系统通知，截获短信或邮件推送中的双因素认证（2FA）验证码以实施账户接管。
  2. 获取设备管理员权限后，即便在 Android 15 环境下仍可执行远程锁屏或触发恢复出厂擦除整机数据。
  3. 在 Custom Tabs 场景下，诱骗授予网站的相机、定位、通知等 Web 权限在系统隐私仪表板中归属浏览器名下，且在卸载恶意应用后仍持续保留，并可绕过传统 Web 防点击劫持隔离假设。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心机制与绕过特征（架构抽象）**：TapTrap 属于权限提升与防御规避类界面劫持技术，不依赖悬浮窗（Overlay）或 Toast，而是滥用同任务栈 Activity 切换期间由调用方指定的编译期 XML 补间动画（极低不透明度与高倍率缩放），使针对悬浮窗设计的 `FLAG_WINDOW_IS_OBSCURED`、`setFilterTouchesWhenObscured`、`setHideOverlayWindows` 与 Android 12 系统级点击劫持防护全部失效。
* **脆弱面判定与缓解设计**：应用受影响需同时满足四项静态特征——组件可被外部拉起、允许同任务栈启动（`standard`/`singleTop`）、未在入口覆写进入动画、未等待进入动画结束即处理用户输入。论文建议在系统层对低不透明度转场（如低于 0.2）阻断触摸并限制最大缩放倍率（如 400%）；应用与浏览器侧则可通过 `onEnterAnimationComplete` 推迟至进入动画完成后再响应点击（Chrome 135 与 Firefox 136 已据此完成修复）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TapTrap: Animation-Driven Tapjacking on Android NotificationListenerService & Device Administrator - USENIX Security 2025](https://taptrap.click/usenix25_taptrap_paper.pdf)
* [TapTrap: Animation-Driven Tapjacking on Android - USENIX Security '25](https://www.usenix.org/conference/usenixsecurity25/presentation/beer)
* [TapTrap: Animation-Driven Tapjacking on Android - Project Page](https://taptrap.click)
