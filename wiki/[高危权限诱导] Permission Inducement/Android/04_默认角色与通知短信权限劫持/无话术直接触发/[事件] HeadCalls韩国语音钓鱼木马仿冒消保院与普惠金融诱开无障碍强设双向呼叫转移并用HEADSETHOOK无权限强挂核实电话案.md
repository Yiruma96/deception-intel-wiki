# [事件] HeadCalls韩国语音钓鱼木马仿冒消保院与普惠金融诱开无障碍强设双向呼叫转移并用HEADSETHOOK无权限强挂核实电话案

* **攻击类型**：移动语音钓鱼（Voice Phishing / Vishing） / 无障碍代点装包与默认通话劫持
* **活跃时间与地区**：2025-08-21 起监测到境内定向分发，2025-11-18 由 S2W 威胁情报中心 TALON 团队公开披露 · 韩国本土移动金融用户
* **涉事软件与样本**：双组件恶意架构 `HeadCalls Loader`（母包加载器，含入口 `MainActivity` 及内置页面 `asset/web/index.html`）与 `HeadCalls`（子包主载荷）；仿冒机构包括韩国消费者院（Korea Consumer Agency）、韩国庶民金融振兴院（Korea Inclusive Finance Agency）及多家金融公司；高危权限与系统能力包括 Android 无障碍服务（Accessibility Service）、默认电话应用接管（Default Phone Application）、电池优化豁免（Battery Optimization Exclusion）、通知访问权限（Notification Access）、悬浮窗覆盖权限（Overlay Permission）、`HEADSETHOOK` 媒体按键事件与 Socket C2 通信

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒公共消保与金融机构钓鱼页引流侧载

* **行为序列与强迫交互**：
  1. 语音钓鱼团伙搭建高仿韩国消费者院、韩国庶民金融振兴院以及多家金融企业的钓鱼网站，诱导韩国本土移动用户点击访问。
  2. 结合挂号信通知、贷款邀约或检方案件查询等常见语音钓鱼诱饵主题，诱使受害者从恶意网站下载安装第一阶段应用 `HeadCalls Loader`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：内置 WebView 仿冒视图麻痹与无障碍静默装包

* **行为序列与强迫交互**：
  1. `HeadCalls Loader` 的 `MainActivity` 首次启动时，立即在 WebView 中加载本地 `asset/web/index.html` 页面，持续向受害者展示伪造的韩国消费者院业务界面以维持信任。
  2. 诱导用户开启 Android 无障碍服务后，`Loader` 释放内部预置的 `HeadCalls` 安装包，并滥用无障碍服务在无用户交互情况下自动完成子包安装与全套危险权限审批。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：默认电话接管与全套后台保活/覆盖权限锁定

* **行为序列与强迫交互**：
  1. `HeadCalls` 被强制安装并启动时已由 `Loader` 代点获批全部高危权限，包括：电池优化白名单（防止后台进程被系统挂起）、通知访问权（借助前台通知维持持久化存活）以及悬浮窗权限（在其他应用上层绘制假拨号盘或通话界面）。
  2. 首次运行期间，木马还会请求将自身设为系统**默认电话应用（Default Phone Application）**，借此取得通话调度与通话记录（Call Log）篡改的完整控制权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Socket 双向呼叫转移与 HEADSETHOOK 强挂核实电话

* **行为序列与强迫交互**：
  1. `HeadCalls` 通过 Socket 通道与 C2 服务器保持通信并实时获取转发号码，配置双向强制呼叫转移：受害者向外拨打调查机关或金融机构的电话、以及上述机构回拨受害者的来电，均会被强制转接至攻击者接听，同时木马同步篡改通话记录并叠加虚假拨号/来电界面。
  2. 当部分受限场景下木马未能获得通话管理权限时，则转为注入 `HEADSETHOOK`（耳机按键）系统事件强行挂断真实通话，并随即切换渲染伪造通话视图完成语音诈骗闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双阶段解耦投递与内嵌诱导视图**：`HeadCalls Loader` 将第二阶段核心载荷 `HeadCalls` APK 预置于包内，首屏通过 `MainActivity` 调用 WebView 渲染 `asset/web/index.html` 仿冒韩国消费者院门户，分离“前端界面欺骗”与“后台无障碍静默安装/代点授权”职责。
* **无障碍代点免交互授权链**：`Loader` 借助无障碍服务绕过人工确认弹窗，直接完成子包落地安装、全部高危权限审批以及向假通话视图跳转。
* **通话权限降级对抗（`HEADSETHOOK` 机制）**：S2W TALON 指出，`HeadCalls` 命名即源于其针对“未授予通话权限”场景的绕过手法——在无法直接调用常规通话挂断接口时触发 `HEADSETHOOK` 事件终止正在进行的核实通话，配合默认电话应用权限与悬浮窗覆盖维持双向呼叫劫持链路。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Detailed Analysis of HeadCalls: Impersonation of Korean Public and Financial Institutions & HEADSETHOOK Call Hijacking - S2W TALON](https://s2w.inc/en/resources/962)
