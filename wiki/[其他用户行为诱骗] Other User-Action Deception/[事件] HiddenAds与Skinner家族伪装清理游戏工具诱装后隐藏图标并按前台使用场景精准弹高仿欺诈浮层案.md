# [事件] HiddenAds与Skinner家族伪装清理游戏工具诱装后隐藏图标并按前台使用场景精准弹高仿欺诈浮层案

* **攻击类型**：Android 隐匿型恶意广告木马（上下文场景感知浮层诱导与归因隐藏）
* **活跃时间与地区**：2017 年 3 月 8 日由 Check Point 披露 `Skinner`（在 Google Play 潜伏逾 2 个月后下架）；Malwarebytes 同期持续追踪 `Android/Trojan.HiddenAds` 家族 · 全球 Android 移动生态 · `Skinner` 在 Google Play 上架期间累计获 **超过 10,000 次**下载
* **涉事软件与样本**：
  * **恶意家族**：`Skinner`（嵌入具备游戏相关功能的应用上架 Google Play）；`Android/Trojan.HiddenAds`（Malwarebytes 对同类高侵扰隐藏广告木马家族的统称，代表变种包括 `Android/Trojan.HiddenAds.UJ`、`Android/Trojan.HiddenAds.BiRa`、`Android/Trojan.HiddenAds.BTGTHB`）
  * **分发渠道**：`Skinner` 通过 Google Play 官方商店分发；`HiddenAds` 主要经由第三方应用商店及各类论坛帖子传播
  * **样本 SHA-256 哈希**：`0ef01f50b829355b73418adcb30b20a3a1f6cb95123afce2c5469cdb25c7f7d0`（`Skinner`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借游戏功能外观或第三方渠道隐蔽诱装

* **行为序列与强迫交互**：
  1. `Skinner` 寄生于一款提供游戏相关功能（game-related features）的常规外观应用上架 Google Play，成功绕过商店审核潜伏超过两个月并累积逾 10,000 次下载。
  2. `HiddenAds` 家族则借助第三方应用市场和论坛分享链接分发，在安装过程中向用户隐瞒广告推送意图，使受害者毫无察觉地完成安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面诱骗原话（主要依赖正常游戏应用功能或第三方安装包名称实施伪装）。

#### 阶段 2：安装后解包混淆与多维度环境反制规避

* **行为序列与强迫交互**：
  1. `Skinner` 安装落地后将内置恶意库文件解包，并运用自定义混淆技术隐藏核心逻辑。
  2. 触发恶意活动前，木马先检测真实用户交互行为（如打开应用程序），并同步校验设备未连接调试器、非模拟器硬件且应用确系通过 Google Play 安装，以规避安全沙箱与自动化检测。
  3. `HiddenAds` 家族在激活后隐蔽自身广告源归属，且可通过更换不同应用名称重新分发以阻碍人工清除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

#### 阶段 3：持续采报运行应用状态与设备位置并对接 C2

* **行为序列与强迫交互**：
  1. 通过前置环境核验后，`Skinner` 将设备地理位置与当前运行中的应用列表上报给 C&C 服务器并请求投放广告载荷。
  2. 木马同时具备在未经用户许可的情况下直接执行 C&C 下发代码的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

#### 阶段 4：按前台应用类别精准投递场景化弹窗诱导误点

* **行为序列与强迫交互**：
  1. 不同于常规粗放式弹窗广告，`Skinner` 引入此前仅见于银行覆盖木马（banker-overlay malware）的场景感知策略——实时判断受害者当前正打开的四类应用：**导航类（navigation apps）、通话类（caller apps）、工具类（utility apps）与浏览器类（browser apps）**。
  2. 针对当前前台应用类别定向投放高度贴合的伪装广告/欺诈浮层，以极低触发频次维持高点击转化率，借小规模静默收割规避批量举报与安全巡检；`HiddenAds` 亦会高强度弹出侵扰性广告，令用户难以定位幕后元凶应用。
* **真实诱骗原话 / 界面文案**：原文未披露弹窗内部展示的具体逐字文案。

---

### 真实样本静态逆向与代码对抗特征

* **延迟解包与四重反分析校验（Skinner）**：恶意组件以自定义混淆方式封装于独立库中，安装后再执行解包；运行前强制核验“真实用户触发打开行为”“无调试器连接”“非模拟器环境”以及“安装来源为 Google Play”四项条件，并支持无授权执行 C&C 远程指令。
* **银行木马级场景化浮层映射**：通过监测导航、通话、工具、浏览器四大高频前台应用分类动态匹配广告展示上下文，从机制上解决传统广告木马盲弹易被察觉与卸载的暴露短板。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Skinner Context-Aware Adware Rears Its Head on Google Play](https://blog.checkpoint.com/security/skinner-adware-rears-ugly-head-google-play)
  * [Android/Trojan.HiddenAds Icon-Hiding Overlay Family Analysis](https://www.malwarebytes.com/blog/detections/android-trojan-hiddenads)
