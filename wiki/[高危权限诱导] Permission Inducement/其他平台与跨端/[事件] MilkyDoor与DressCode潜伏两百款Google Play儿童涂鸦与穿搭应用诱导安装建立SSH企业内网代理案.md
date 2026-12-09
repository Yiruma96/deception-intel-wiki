# [事件] MilkyDoor与DressCode潜伏两百款Google Play儿童涂鸦与穿搭应用诱导安装建立SSH企业内网代理案

* **攻击类型**：官方应用商店重打包投毒与内网跳板代理（通过向 Google Play 热门儿童与休闲应用植入低权限恶意 SDK，诱导员工在自带办公手机安装后，于后台经 22 端口加密建立 SSH 远程端口转发与 SOCKS 代理穿透企业防火墙）
* **活跃时间与地区**：早期关联 SDK 样本可追溯至 `2016 年 8 月`（初始为广告集成模块，自 `1.0.3` 版引入后门，分析期版本为 `1.0.6`），趋势科技于 `2017 年 4 月 20 日`公开披露（`2017 年 4 月 23 日`修订补充下载量范围，已同步配合 Google 下架涉事应用） · 全球个人及企业自带移动设备（BYOD）办公网络 · 共在 Google Play 发现 **200 款** 染毒独立应用，其中代表样本 `Hairstyles step by step` 单款安装量达 **500,000–1,000,000** 次（累计评价 **3,130** 条、评分 **4.2** 星）
* **涉事软件与样本**：
  * **恶意家族**：`MilkyDoor`（趋势科技检出名 `ANDROIDOS_MILKYDOOR.A`），系企业内网代理木马 `DressCode`（`ANDROIDOS_SOCKSBOT.A`）的升级继任者
  * **伪装应用与开发者**：**200** 款被重打包篡改的 Google Play 休闲娱乐应用，题材覆盖儿童读物（books for children）、涂鸦工具（Doodle applications）与时尚穿搭指南（style guides）；实景披露样本为 `Hairstyles step by step`（开发者 `EasyMakeUp`，分类 `Entertainment`，当前版本 `1.2.3`，更新日期 `2016-12-20`，内容分级 `3+`，标示 `Contains ads`）
  * **进程与网络标识**：后台独立进程 `android.process.s`；第三方 IP/地理坐标查询服务 `freegeoip[.]net`；C2 返回含 SSH 主机/账密的 JSON 配置并调用开源 `JSch` 库建立 **TCP 22 端口** SSH2 远程动态端口转发与 SOCKS 代理（涉事应用签名证书之一关联高关注度网络间谍/窃密活动，同一通道亦关联俄罗斯 BBS 广告流量套利服务）
  * **权限特征**：未申请敏感/高危系统权限，仅使用常规应用联网与基础权限运行
  * **样本哈希**：趋势科技研究报告正文未直接内联具体 SHA-256（指向外部 Appendix；无本地实样）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：热门儿童与休闲应用重打包上架 Google Play 引流

* **行为序列与强迫交互**：
  1. 攻击者挑选在官方商店具备高人气的正版儿童读物、涂鸦及穿搭指南类应用，将其重新打包并植入 `MilkyDoor` 恶意 SDK 后重新上架 Google Play。
  2. 依托合法娱乐内容、含广告免费声明与高分评价吸引用户与企业 BYOD 员工下载（如 `EasyMakeUp` 推出的 `Hairstyles step by step` 累积 `3,130` 条评价、评分高达 `4.2` 星，安装区间达 `500,000–1,000,000` 次）。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店染毒应用展示详情页原文（实景截图提取）】**
> * 商店卡片及详情信息：`"Hairstyles step by step"` / `"EasyMakeUp"` / `"Entertainment"` / `"3+"` / `"Contains ads"` / `"Installs: 500,000 - 1,000,000"` / `"Updated: December 20, 2016"` / `"Current Version: 1.2.3"`（分步发型指南 / EasyMakeUp / 娱乐分类 / 3+ 分级 / 含广告 / 安装量 50 万至 100 万 / 更新于 2016 年 12 月 20 日 / 版本 1.2.3）

![阶段 1 实景（报告原图）：潜伏 MilkyDoor 后门的 Google Play 应用 Hairstyles step by step 商店展示页](../../assets/report_screenshots/p1_perm/www-trendmicro-com-04663c5743_01f15444.png)

![阶段 1 实景（报告原图）：该应用在 Google Play 的评分分布（4.2 星 / 3,130 条评价）及 50 万–100 万次安装量页](../../assets/report_screenshots/p1_perm/www-trendmicro-com-04663c5743_ec64c769.png)

#### 阶段 2：低权限静默安装与伪系统进程常驻

* **行为序列与强迫交互**：
  1. 染毒应用因保留完整原版休闲功能且不申领任何高危敏感权限，下载、安装与正常使用期间不会弹出异常授权询问或引起员工警觉。
  2. 应用在后台利用 `AndroidManifest.xml` 独立拉起名为 **`android.process.s`** 的进程，刻意模仿 Android 原生系统进程命名风格，借正常通信外观掩护长期驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：地理网络定位与 22 端口 SSH2 加密隧道建立

* **行为序列与强迫交互**：
  1. 染毒应用激活后主动向第三方服务器 `freegeoip[.]net` 发起请求，获取受害终端的当前 IP 地址、国家、城市与经纬度信息。
  2. 木马将定位与网络信息回传至 C2 服务器，获取包含 SSH 服务器主机、用户名与口令的 JSON 控制数据。
  3. 恶意模块调用集成在应用内的纯 Java SSH2 实现库 **`JSch`（Java Secure Channel）**，主动向外连至攻击者 SSH 服务器开启 **22 端口** 加密通信；借助常规防火墙极少拦截的 22 端口与 SSH 加密信道，恶意流量得以伪装混入正常网络通信并规避内容嗅探。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：SOCKS 动态内网穿透、企业服务器侦察与点击欺诈套利

* **行为序列与强迫交互**：
  1. 当携带该应用的 BYOD 员工手机接入企业内部 Wi-Fi 后，攻击者借助 SSH 远程端口转发结合 SOCKS 动态代理，无需用户知情或授权即可直接绕过企业外部防火墙，对内网 Web、FTP、SMTP 服务器及缺乏认证机制的内部 MongoDB / ElasticSearch 数据库实施 IP 轮询扫描、数据窃取与勒索渗透。
  2. 趋势科技进一步溯源俄语 BBS 上的流量套利广告服务，确认攻击者同时利用这套加密 SSH 代理通道制造虚假访问流量并实施广告点击欺诈牟利。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **进程隐匿与 SDK 演化脉络**：恶意代码寄生于集成 SDK（分析版本 `1.0.6`），历史版本自 `2016 年 8 月`以广告插件形式出现，于 `1.0.3` 版起新增代理后门；通过在 `AndroidManifest.xml` 中为恶意组件单独声明 `android.process.s` 进程，实现恶意逻辑与前台娱乐界面的进程级分离及系统化命名掩护。
* **从 `DressCode` 到 `MilkyDoor` 的加密升级**：相较前代 `DressCode`（`ANDROIDOS_SOCKSBOT.A`）直接建立常规 SOCKS 代理，`MilkyDoor` 通过 `JSch` 与 `freegeoip[.]net` 协同，升级为“SOCKS 协议 + Port 22 SSH2 远程动态端口转发”双层封装架构，在不依赖高危敏感系统权限的条件下达成强穿透性与流量加密隐蔽性；此外，部分染毒应用使用的代码签名证书被追踪至高关注度网络间谍与信息窃密行动。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DressCode Android Malware Successor MilkyDoor Turns 200 Google Play Apps into Enterprise SOCKS Proxies](https://www.trendmicro.com/en_us/research/17/d/dresscode-android-malware-finds-successor-milkydoor.html)
