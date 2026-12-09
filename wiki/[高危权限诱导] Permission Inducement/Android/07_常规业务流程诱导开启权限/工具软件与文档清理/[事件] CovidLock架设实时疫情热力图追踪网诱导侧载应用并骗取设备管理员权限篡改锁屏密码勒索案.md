# [事件] CovidLock架设实时疫情热力图追踪网诱导侧载应用并骗取设备管理员权限篡改锁屏密码勒索案

* **攻击类型**：Android 锁屏勒索软件（架设虚假实时疫情追踪站诱导侧载、欺骗激活设备管理员与辅助功能权限、强制重设锁屏密码并弹窗勒索）
* **活跃时间与地区**：2020年3月发现（主站 `coronavirusapp[.]site` 注册于 2020年3月8日；截至 2020年3月15日观察到勒索比特币钱包尚无付款记录） · 面向全球 Android 用户（对未设置屏幕解锁密码的设备直接生效；注册信息指向摩洛哥个体，且基础设施与既往色情应用分发活动关联） · 勒索金额为每台设备 100 美元等值比特币（48 小时内支付）
* **涉事软件与样本**：恶意应用名 `CovidLock` / `Coronavirus Tracker`（`COVID 19 TRACKER`）；钓鱼与分发域名：`coronavirusapp[.]site`（早期嵌入 `infection2020[.]com` iframe，后切换复用 DoMobile 资源）、`dating4sex[.]us`（开放目录同时托管同款 APK 及色情应用 `EroFlix`）、`dating4free[.]us`、`perfectdating[.]us`、`redditdating[.]us`；勒索信动态拉取链：`bit.ly` 短链重定向至 `https://pastebin[.]com/zg6rz6qT` 及 `https://pastebin[.]com/GK8qrfaC`；关联注册邮箱 `rolling8dice@gmail[.]com`；APK 样本哈希：MD5 `69a6b43b5f63030938c578eec05993eb`，SHA-256 `c844992d3f4eecb5369533ff96d7de6a05b19fe5f5809ceb1546a3f801654890`；硬编码静态解锁 PIN `4865083501`；高危权限 `BIND_DEVICE_ADMIN` 与 `BOOT_COMPLETED` 自启接收器

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（架设实时疫情热力图追踪站诱导侧载）

* **行为序列与强迫交互**：
  1. 攻击者于 2020年3月8日注册 `coronavirusapp[.]site`，早期通过 iframe 直接嵌套第三方疫情追踪站点 `infection2020[.]com` 的地图，数日后改用 DoMobile 资源构造页面，顶部横幅均诱导访客下载所谓提供实时疫情追踪与热力图可视化的 Android 客户端。
  2. 同一 SSL 证书关联域名 `dating4sex[.]us` 的开放目录亦同时对外提供该恶意 APK 下载。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼网页标语与界面文案（来自报告截图实证）】**
> * `"Coronavirus Tracker"`（中文直译：冠状病毒追踪器）
> * `"Track Real-Time Coronavirus outbreak in Your Street, City and State"`（中文直译：追踪您所在街道、城市和州的实时冠状病毒疫情暴发）

![阶段 1 实景（报告原图）：coronavirusapp.site 钓鱼网页展示 COVID 19 TRACKER 图标及实时疫情热力图下载宣传界面](../../../../assets/report_screenshots/p1_perm/www-domaintools-com-5e541e6034_a97a6bc7.png)

#### 阶段 2：侧载安装与启动自启检测

* **行为序列与强迫交互**：
  1. 用户从第三方网页侧载安装 APK，应用清单中注册了 `BOOT_COMPLETED` 开机自启广播以确保重启后持久化驻留。
  2. 应用在初始安装与启动检测阶段不发起异常域名 DNS 请求，而是先检查当前运行环境是否已获取设备管理员身份；若未获得，则进入应用内交互诱导流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权（诱导激活设备管理员与辅助功能）

* **行为序列与强迫交互**：
  1. 应用主界面以黑红世界地图为背景，将高危系统权限包装为“附近患者即时锁屏警报”与“主动疫情统计监测”的必要前置功能，诱导用户依次点击右侧白色 `"ACTIVATE"`（激活设备管理员）与 `"GRANT"`（开启辅助功能）按钮。
  2. 界面底部同时提供醒目的红色 `"SCAN AREA FOR CORONAVIRUS"` 按钮引导用户触发核心恶意流程。
* **真实诱骗原话 / 界面文案**：

> **【应用内高危权限诱导界面文案（来自报告截图实证）】**
> * `"Activate lock screen to get instant alert when a coronavirus patient is near you"` — 按钮 `"ACTIVATE"`（中文直译：激活锁屏以在附近有冠状病毒患者时获取即时警报 — 按钮：激活）
> * `"Enable app in Accessibility for active stats monitoring"` — 按钮 `"GRANT"`（中文直译：在辅助功能中启用应用以进行主动统计监测 — 按钮：授予）
> * `"SCAN AREA FOR CORONAVIRUS"`（中文直译：扫描区域内的冠状病毒）

![阶段 3 实景（报告原图）：COVID 19 TRACKER 应用内以附近患者警报与统计监测为由诱导激活锁屏控制与辅助功能权限界面](../../../../assets/report_screenshots/p1_perm/www-domaintools-com-5e541e6034_0b6ae113.png)

#### 阶段 4：强制重设锁屏密码、锁死设备与比特币勒索收割

* **行为序列与强迫交互**：
  1. 一旦用户批准 `BIND_DEVICE_ADMIN` 设备管理员请求，恶意软件对未预设屏幕密码的设备强制修改锁屏解锁凭据，彻底剥夺受害者对手机的控制权（Android Nougat 起对已预设锁屏密码的设备存在防护限制）。
  2. 随后应用通过内置 `bit.ly` 短链访问 `https://pastebin[.]com/zg6rz6qT` 动态拉取比特币钱包地址与勒索文案并置顶全屏渲染（方便攻击者随时替换收款地址）；受害者点击界面上的 `"Web Designus"` 按钮则会跳转至第二处 Pastebin 页面（`https://pastebin[.]com/GK8qrfaC`）获取所谓解密指令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述勒索信内容】**
> * 勒索画面附带 GPS 追踪警告，要求受害者在 48 小时内支付价值 100 美元的比特币以换取解锁解密，并威胁逾期将擦除通讯录、照片、视频与手机内存数据，同时公开泄露受害者的社交媒体账号。

---

### 真实样本静态逆向与代码对抗特征

* **清单配置与持久化机制**：通过 `apktool` 对样本 APK 进行静态解包可见，`AndroidManifest.xml` 显式声明 `BOOT_COMPLETED` 开机广播监听以实现重启驻留，并申请 `BIND_DEVICE_ADMIN` 高危系统控制权限。
* **权限提权与硬编码解锁缺陷**：反编译 Java 字节码显示，应用内置管理员状态校验逻辑，并在未获授权时循环调起设备管理器激活请求；值得注意的是，作者未对解锁密钥实施任何代码混淆，直接在 `verifyPin` 校验逻辑中硬编码了明文静态解锁 PIN（`4865083501`），当用户输入正确或错误 PIN 时仅弹出对应提示消息。
* **动态外联与收款解耦**：勒索页面并未将比特币收款钱包写死在安装包内，而是通过 `bit.ly` 短链跳转 Pastebin 动态拉取勒索载荷，实现收款地址的远程热更新。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CovidLock: Mobile Coronavirus Tracking App Coughs Up Screen-Lock Ransomware - DomainTools](https://www.domaintools.com/blog/covidlock-mobile-coronavirus-tracking-app-coughs-up-ransomware)
  * [CovidLock Update: Deeper Manifest & Device Admin Analysis - DomainTools](https://www.domaintools.com/blog/covidlock-update-coronavirus-ransomware)
