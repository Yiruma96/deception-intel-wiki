# [事件] PhantomLance仿冒浏览器清理工具上架商店诱授位置通话短信权限窃密

* **攻击类型**：移动间谍软件与供应链伪装 · 仿冒实用工具上架应用商店、静默提权与多阶段动态载荷窃密
* **活跃时间与地区**：基础设施最早注册于 2015 年 12 月，野外活跃期为 2016 年至 2020 年初（最新 Google Play 样本上架于 2019 年 11 月 6 日，后经通报下架） · 主要针对东南亚与南亚地区（印度、越南、孟加拉国、印度尼西亚，以及尼泊尔、缅甸、马来西亚） · 卡巴斯基遥测观测到约 300 起 Android 设备感染攻击
* **涉事软件与样本**：恶意家族 PhantomLance（中等置信度归因于 OceanLotus APT）；伪装应用上架 Google Play 及 `apkpure[.]com`、`apkcombo[.]com` 等第三方镜像站，包括浏览器清理工具 `Browsers Turbo - Scanner and Cleaner`（`com.zimice.browserturbo`，伪造开发者 `malcesshartspur`）、`com.zonjob.browsercleaner`、`Ads Skipper`（`com.unianin.adsskipper`）、`com.physlane.opengl`，以及越南本地化诱饵 `Tim quan nhau`（`com.luxury.BeerAddress`）、`Địa Điểm Nhà Thờ`（`com.codedexon.churchaddress`）、`Tin 247`（`bulknewsexpress.news`）等；内嵌二/三阶段载荷包名 `com.android.play.games`、`com.android.process.gpsp`，签名证书含 `CN=Lotvolron`、`CN=Ventoplex`；每样本配置 3 个冗余子域 C2（如 `cloud.anofrio[.]com`、`video.viodger[.]com`、`api.anaehler[.]com` 等，部分基础设施关联 IP `188.166.203[.]57`）；代表性样本 MD5：`2e06bbc26611305b28b40349a600f95c`（Google Play v1）、`83cd59e3ed1ba15f7a8cadfe9183e156`（v2.1 载荷）、`243e2c6433815f2ecc204ada4821e7d6`（v3 未混淆载荷）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造虚假开发者档案与伪装实用工具上架

* **行为序列与强迫交互**：
  1. 攻击者通过注册同名 GitHub 账号并仅托管一份伪造最终用户许可协议（EULA）的方式，批量打造看似合规的开发者身份。
  2. 将应用伪装为浏览器缓存清理、广告跳过、字体美化或越南本地查餐厅/教堂/新闻软件，先提交不含恶意载荷的干净初始版本（如 v1.0）通过 Google Play 审核，随后同步扩散至第三方镜像商店。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店伪装应用介绍（Browsers Turbo）】**
> * `"Browsers Turbo is a smartphone browsers cleaner. Browsers Turbo can clean your browsing history, site data, cached images and files, temporary files."`（“Browsers Turbo 是一款智能手机浏览器清理工具，可清理您的浏览记录、网站数据、缓存图片与文件及临时文件。”）
> * `"Cleanup browsing history, search history / Cleanup cached images and temporary files / Cleanup cookies, saved passwords, autofill form data and site data / Freeup phone storage"`（“清理浏览与搜索记录 / 清理缓存图片与临时文件 / 清理 Cookie、已保存密码、自动填充表单与网站数据 / 释放手机存储空间”）
>
> **【第三方商店越南本地化诱饵简介（报告英译自越南语）】**
> * `"Information about churches near you or the whole of Vietnam, information about patronies, priests, phone numbers, websites, email, activities, holidays..."`（“提供您附近或越南全境教堂的信息，包括主保、神父、电话、网站、邮箱、活动与节日等……”）

![阶段 1 实景（报告原图）：伪装为浏览器清理工具 Browsers Turbo 的 Google Play 上架界面](../../../../assets/report_screenshots/p1_perm/securelist-com-31a0e0dbab_35289328.png)

#### 阶段 2：版本更新投毒与高权限运行诱导

* **行为序列与强迫交互**：
  1. 待初始干净版本站稳商店渠道后，攻击者推送后续更新版本（如 v2.0）夹带释放器与加密窃密载荷，借商店自动或手动更新进入受害者设备。
  2. 部分清理类伪装应用以“仅在已 Root 设备上可执行浏览器缓存清理”为由，引导设备以高权限环境运行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 部分仿冒清理应用（如 `Browser Cleaner`）向用户提示，应用仅能在已获取 Root 权限的设备上正常工作，清理浏览器缓存必须赋予其 Root 权限。

#### 阶段 3：隐蔽权限获取与多阶段载荷解密加载

* **行为序列与强迫交互**：
  1. 应用清单文件刻意隐去高危权限声明以规避商店静态检查，改在运行时通过代码动态申请，或在具备 Root 权限的 Android SDK ≥ 19 设备上借隐藏系统接口实现无感授权。
  2. 释放器按版本不同，从本地加密资源或外部云配置（如 Firebase Remote Config）获取密钥，在端内解密重构后续恶意 APK 并通过反射动态加载执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：设备画像回传与按需定向窃密

* **行为序列与强迫交互**：
  1. 载荷启动后向冗余 C2 子域上报设备型号、系统版本及已安装应用列表，使攻击者能针对目标设备环境动态下发适配插件（含潜在提权模块）。
  2. 长期在后台窃取受害者的地理位置、通话记录、通讯录与短信内容，并借助原生守护进程组件维持驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **清单隐藏与反射静默授权**：各版本载荷均避免在 `AndroidManifest.xml` 中直接暴露敏感权限，转而在 DEX 中动态请求；当检测到 Root 环境时，利用反射机制调用未公开的 `AppOpsManager` 系统接口静默修改应用权限状态，完全绕过常规用户授权交互。

![静态逆向（报告原图）：样本通过反射调用 AppOpsManager 隐藏接口实现静默权限操作](../../../../assets/report_screenshots/p1_perm/securelist-com-31a0e0dbab_a28b5b62.png)

* **多版本演进与密钥外置规避**：卡巴斯基按复杂度将样本划分为 v1 至 v3——v1 为无释放器的明文载荷；v2/v3 将加密载荷封装或分片隐藏于 `assets` 资源并配以完整性校验与反射加载；2020 年出现的 v2.1 更将解密密钥外置至 Google Firebase Remote Config，且包含修复受损文件头以释放三阶段载荷的设计。
* **持久化与跨平台代码同源**：早期版本借 `MarsDaemon`、v2.1 借定制化原生守护组件维持后台存活；核心通信解析结构（如 `Parser`/`Converter`/`Packet` 类模式）及每样本三冗余 C2 配置与 OceanLotus 过往 Android 及 macOS 后门高度重合。
* **防御与检测重点**：应用市场与端侧防护需对“首发无害、更新夹带加密资产/动态加载器”的行为实施版本差分审计，同时严密监控工具类应用反射调用隐藏系统权限接口及异常访问通话、短信、位置数据的越权行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky Securelist: PhantomLance Mobile Spyware](https://securelist.com/apt-phantomlance/96772)
