# [事件] Backdoor.MAC.Eleanor伪装拖拽式文档转换器EasyDoc上架软件站诱导绕过拦截开启Tor远控与摄像头偷拍案

* **攻击类型**：高危权限诱导 · 伪装实用工具诱导绕过未签名应用拦截 + Tor 隐匿服务网页后门与摄像头偷拍
* **活跃时间与地区**：2016 年 4 月至 2016 年 7 月（首次 Pastebin 地址上传记录始于 2016-04-19，Bitdefender 与 Malwarebytes 于 2016-07 公开披露） · 面向全球 Mac OS X 用户
* **涉事软件与样本**：
  * **恶意家族**：`Backdoor.MAC.Eleanor`（Bitdefender 命名） / `OSX.Backdoor.Eleanor`（Malwarebytes 命名）
  * **伪装载体**：`EasyDoc Converter.app`（通过 Platypus 封装脚本构造，上架于第三方 Mac 软件下载站 MacUpdate；该软件页面保留了 2014 年至 2016-03-26 的 4.5–5 星历史评价，疑似原应用被弃用后遭攻击者接管篡改）
  * **代码签名**：未经过 Apple Developer ID 数字签名（Unsigned）
  * **持久化组件路径**：隐藏工作目录 `/Users/<username>/Library/.dropbox/`；仿冒 Dropbox 的三个 LaunchAgents 自启项 `com.getdropbox.dropbox.integritycheck.plist`、`com.getdropbox.dropbox.timegrabber.plist`、`com.getdropbox.dropbox.usercontent.plist`
  * **关联工具与 C2 渠道**：Tor Hidden Service（暴露本地 PHP 网页后门控制面板 `b374k`）、`pastebin.com`（存放经 RSA 与 Base64 加密的受害机 `.onion` 地址）、`wacaw`（命令行摄像头图像与视频采集工具）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接管高评分旧软件并在第三方下载站诱导获取

* **行为序列与强迫交互**：
  1. 攻击者在知名 Mac 软件聚合站 MacUpdate 上分发名为 `EasyDoc Converter` 的免费应用，该页面保留了 2014 年至 2016 年 3 月期间的大量 4.5 至 5 星历史评价，借既有口碑降低用户戒心。
  2. 受害者因转换文档格式需求前往下载；Malwarebytes 研究人员实测从 MacUpdate 下载该应用时，下载器还会同时捆绑分发额外广告软件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 宣称可将特定较少见文件格式免费转换为 Microsoft Word 文档的拖拽式文件转换工具（"purports to convert a couple file formats into Microsoft Word files"）。

#### 阶段 2：诱导用户手动放行未签名应用并展示空壳拖拽界面

* **行为序列与强迫交互**：
  1. 由于 `EasyDoc Converter.app` 未配备 Apple Developer ID 签名，Mac OS X 默认会拦截其运行，但用户仍可通过系统手动放行操作强制打开应用。
  2. 应用启动后前台仅呈现一个仿冒拖拽式文档转换器的空壳界面，不具备任何实际文档转换功能，与此同时在后台直接触发恶意脚本下载并执行后门部署。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：探测主机防火墙并伪装 Dropbox 持久化驻留

* **行为序列与强迫交互**：
  1. 后台脚本首先检测系统中是否安装了出站防火墙 Little Snitch，若未检测到 Little Snitch 且机器尚未被感染，则继续安装后门组件。
  2. 恶意程序在用户目录的 `Library` 下创建隐藏文件夹 `/Users/<username>/Library/.dropbox/`（不同于合法 Dropbox 安装在用户根目录的 `.dropbox` 文件夹），用于存放可执行文件与工具。
  3. 随后在 `LaunchAgents` 中注册三个仿冒 Dropbox 命名的自启配置（`integritycheck`、`timegrabber`、`usercontent`），实现开机自启并分别拉起 Tor 隐藏服务、本地 PHP 网页服务与 Pastebin 代理。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Tor 洋葱暗网面板远控、文件系统接管与摄像头偷拍

* **行为序列与强迫交互**：
  1. Pastebin 代理将受害机器生成的唯一 Tor `.onion` 隐藏服务地址经公钥 RSA 加密与 Base64 编码后上传至 `pastebin.com`，供攻击者检索定位受害主机。
  2. 攻击者通过 Tor 访问本地架设的 PHP 网页控制端并在密码鉴权后获取整机控制权，可执行文件管理（浏览、编辑、上传、下载、打包）、系统命令与多语言脚本（PHP、Perl、Python、Ruby、Java、C）执行、反弹/绑定 Shell 获取 root 命令权限、简单数据包构造探测防火墙规则、数据库管理、进程管理与带附件发送邮件等操作。
  3. 后门调用内置的命令行工具 `wacaw` 静默调用 Mac 内置摄像头拍摄照片与录制视频，并通过图库面板与守护进程回传窃密数据或拉取后续更新脚本。

![阶段 4 实景（报告原图）：攻击者通过 Tor .onion 地址访问受害机本地 PHP 控制面板（b374k 3.2.3）查看 .dropbox 隐藏目录](../../assets/report_screenshots/p1_perm/www-bitdefender-com-e45738a164_54897351.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **封装与持久化结构特征**：样本采用开源封装器 Platypus 将恶意 Shell 脚本打包为 `EasyDoc Converter.app`，未携带任何 Apple 开发者签名证书（导致无法通过证书吊销机制一键失效）。
* **隐蔽驻留与规避检测设计**：
  * 启动脚本前置检测 `Little Snitch` 进程或安装状态，遇安全拦截工具即中止部署；
  * 全部持久化文件集中存放于 `/Users/<username>/Library/.dropbox/`，并通过 `com.getdropbox.dropbox.integritycheck.plist`、`com.getdropbox.dropbox.timegrabber.plist`、`com.getdropbox.dropbox.usercontent.plist` 三个伪装成云盘组件的 `LaunchAgents` 维持生存周期；
  * 通信层面利用 Tor Hidden Service 穿透 NAT 并隐匿控制流量，同时以 `pastebin.com` 作为加密 `.onion` 地址的非直接信标通道。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Backdoor.MAC.Eleanor Allows Full Access and Webcam Capture via EasyDoc Converter - Bitdefender](https://www.bitdefender.com/en-us/blog/labs/new-mac-backdoor-nukes-os-x-systems)
  * [New Mac Backdoor Malware Eleanor Analysis - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2016/07/new-mac-backdoor-malware-eleanor)
