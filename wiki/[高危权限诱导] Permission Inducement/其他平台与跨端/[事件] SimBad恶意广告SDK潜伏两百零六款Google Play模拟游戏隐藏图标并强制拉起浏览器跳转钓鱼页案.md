# [事件] SimBad恶意广告SDK潜伏两百零六款Google Play模拟游戏隐藏图标并强制拉起浏览器跳转钓鱼页案

* **攻击类型**：供应链恶意广告 SDK 投毒 · 隐藏图标持久化 · 强制浏览器钓鱼与恶意应用导流
* **活跃时间与地区**：2019 年 3 月披露（Check Point Research，2019-03-13） · 全球范围（非定向攻击） · 累计波及 Google Play 商店 206 款应用，总下载量近 1.5 亿次（上报后已由 Google 下架）
* **涉事软件与样本**：恶意广告家族 `SimBad`；投毒组件 `RXDrioder` SDK；C2 及基础设施域名 `addroider[.]com`（`www[.]addroider.com`，基于开源 Parse Server，GoDaddy 隐私保护注册，WhoIS 显示曾过期 7 个月疑似被劫持停放域名）；受感染载体以模拟驾驶、工程机械、实用工具类游戏与应用为主，头部代表包括 `Snow Heavy Excavator Simulator`（`com.heavy.excavator.simulator.driveandtransport`，1,000 万次安装）、`Hoverboard Racing`（`com.hoverboard.racing.speed.simulator`，500 万次安装）、`Real Tractor Farming Simulator`（`com.zg.real.tractor.farming.simulator.game`，500 万次安装）及 `Volumen booster & Equalizer`（`com.volumen.booster.equalizer`，500 万次安装）等共 206 款应用

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：供应链伪装与开发者诱骗集成

* **行为序列与强迫交互**：
  1. 攻击者通过 `addroider[.]com` 将含恶意逻辑的 `RXDrioder` 包装为正常广告聚合 SDK，诱骗多国应用开发者在不知情的情况下将其集成进合法应用。
  2. 集成该 SDK 的 206 款模拟游戏与工具应用上架 Google Play 商店，凭借正常功能积累近 1.5 亿次下载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向开发者的具体推广话术。

#### 阶段 2：安装驻留与指令拉取

* **行为序列与强迫交互**：
  1. 受害者从 Google Play 下载并安装受感染应用后，内嵌的 `SimBad` 注册监听系统开机完成（`BOOT_COMPLETE`）与屏幕解锁（`USER_PRESENT`）事件。
  2. 应用在后台自动连接 `www[.]addroider.com` 远控节点，按远端下发指令激活后续恶意行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐藏桌面图标与防卸载干扰

* **行为序列与强迫交互**：
  1. 收到远端隐藏指令后，恶意 SDK 将宿主应用图标从系统桌面启动器中移除。
  2. 受害者无法在主屏幕定位应用入口，增加了常规识别与卸载排查的阻力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：后台广告轰炸、强制拉起浏览器钓鱼与应用导流

* **行为序列与强迫交互**：
  1. 设备解锁或日常使用期间，恶意模块在应用外部持续触发后台广告展示与通知推送。
  2. 根据远控指令强行拉起系统浏览器访问攻击者构造的跨平台钓鱼页，对受害者实施定向凭据诱骗。
  3. 强制跳转 Google Play 或 9Apps 指定搜索词/应用详情页进行恶意导流变现，并具备从指定服务器触发远程应用安装以升级后续恶意载荷的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体钓鱼页或弹窗文案。

---

### 真实样本静态逆向与代码对抗特征

* **触发与持久化架构**：利用 Android 广播机制绑定 `BOOT_COMPLETE` 与 `USER_PRESENT` 意图，确保设备重启及用户亮屏解锁时自动唤醒恶意服务。
* **指令分发机制**：样本内置基于 `cmdId`（1–9）的远控指令分派结构，涵盖图标隐藏（`removeIcon`）、自启控制（`enable_startup`）、通知弹窗（`showNotification`）、商店跳转与关键词检索（`openGPMarket`、`gpDetails`、`search`）、缓存与广告任务管理（`clearCachedResults`、`cancelAdJobs`）以及强制浏览器跳转（`openBrowser`）。
* **远控后端特征**：C2 节点部署开源 Parse Server 后端提供云端指令与推送接口；其 Web 管理入口呈典型面板登录形态，且页面中的 `Register` 与 `Sign Up` 链接均失效并回跳登录页。

![阶段 2–4 实景（报告原图）：Check Point 披露的 SimBad 远控指令分派逻辑（cmdId 1–9）](../../assets/report_screenshots/p1_perm/research-checkpoint-com-590f90d100_04ddf048.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SimBad: A Rogue Adware and Phishing Campaign On Google Play](https://research.checkpoint.com/2019/simbad-a-rogue-adware-campaign-on-google-play)
