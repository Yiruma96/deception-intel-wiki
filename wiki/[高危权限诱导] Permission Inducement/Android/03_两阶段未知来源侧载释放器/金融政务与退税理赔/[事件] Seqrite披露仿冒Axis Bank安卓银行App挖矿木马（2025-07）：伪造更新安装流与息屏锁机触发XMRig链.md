# [事件] Seqrite披露仿冒Axis Bank安卓银行App挖矿木马（2025-07）：伪造更新安装流与息屏锁机触发XMRig链

* **攻击类型**：社会工程学伪装（初始访问） · 高危权限诱导 · 终端资源劫持（隐蔽挖矿）
* **活跃时间与地区**：2025 年 7 月披露 · 印度/南亚地区（面向 Axis Bank 用户群）；Seqrite 实测锁屏挖矿 30 分钟设备温度由 32.0°C 升至 45.0°C，进程占用逾 746% CPU 及约 2.3 GB（27.5%）内存。
* **涉事软件与样本**：仿冒应用“Axis Card”（仿冒印度 Axis Bank 银行卡服务）；恶意家族 `Android.Dminer.A`（内置衍生自 XMRig 的原生挖矿组件 `d-miner`）；钓鱼域名 `getxapp[.]in`；载荷分发与矿池基础设施涉及 GitHub、Cloudflare Pages 及 `uasecurity[.]org`（含 `pool.uasecurity[.]org`）；核心声明权限包含 `REQUEST_INSTALL_PACKAGES`、`WAKE_LOCK`、`INTERNET` 及开机自启广播接收。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行钓鱼引流

* **行为序列与强迫交互**：
  1. 攻击者搭建高仿 Axis Bank 信用卡申请与积分回馈页面的钓鱼站点 `getxapp[.]in`，并通过 WhatsApp 等社交渠道扩散链接。
  2. 页面以高额开卡积分与双倍线上消费奖励为诱饵，引导受害者绕过官方应用商店下载仿冒应用“Axis Card”。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼落地页诱导文案】**
> * `"5000 EDGE REWARD Points as Welcome benefit with REWARDS Credit Card"`（办理 REWARDS 信用卡享 5000 EDGE 奖励积分迎新礼遇）
> * `"DOWNLOAD OUR APP — Enjoy 2X REWARDS Points* on online spends with our Credit Card — Download Now"`（下载我们的应用——使用信用卡线上消费享双倍奖励积分——立即下载）

![阶段 1 实景（报告原图）：仿冒 Axis Bank 信用卡积分与诱导下载应用的钓鱼站点 getxapp.in](../../../../assets/report_screenshots/p1_perm/www-seqrite-com-e5fc298073_2175f565.png)

#### 阶段 2：诱导侧载与后台权限请求

* **行为序列与强迫交互**：
  1. 受害者通过钓鱼页或社交链接侧载安装伪装应用“Axis Card”。
  2. 应用首次启动即请求后台持续运行许可，并结合清单声明的网络与唤醒锁权限为后续无人值守驻留做准备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪造应用更新流与静默落盘

* **行为序列与强迫交互**：
  1. 应用向用户展示虚假更新界面，诱导点击醒目的更新按钮并触发安装提示，最终以“安装程序已过期”结束，不提供任何真实银行业务功能，借此转移注意力并促使用户忽略该应用。
  2. 虽声明 `REQUEST_INSTALL_PACKAGES` 权限以增强更新假象，实则未执行任何 APK 安装，转而在后台轮询多处外部托管源拉取加密原生载荷并解密写入应用私有存储。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（虚假更新弹窗与界面文案）】**
> * 界面宣称已新增功能并展示醒目的 `"UPDATE"`（更新）按钮，点击后弹出 `"Install"`（安装）提示，随后以安装程序已过期（installer has expired）收尾。

#### 阶段 4：锁屏状态触发持久挖矿与资源耗损

* **行为序列与强迫交互**：
  1. 恶意应用以周期轮询方式持续监控设备电量、充电状态与屏幕锁屏状态。
  2. 一旦检测到设备锁屏，即在后台启动加密原生挖矿进程，通过 TLS 连接矿池执行门罗币 RandomX 算法挖矿（8 线程、约 2.3 GB 内存）。
  3. 当用户解锁设备时，挖矿进程立即中止并切回静默监控状态，待再次锁屏时自动恢复，通过锁屏—解锁循环规避用户卡顿感知，长期造成异常发热、电量骤降及硬件损耗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：仿冒应用从钓鱼侧载、虚假界面掩护到锁屏触发与解锁暂停的完整挖矿循环流程](../../../../assets/report_screenshots/p1_perm/www-seqrite-com-e5fc298073_ef6ed7fa.png)

---

### 真实样本静态逆向与代码对抗特征

* **欺骗性权限与清单结构**：样本在 `AndroidManifest.xml` 中同时声明联网、唤醒锁及应用内安装权限（`REQUEST_INSTALL_PACKAGES`），利用虚假更新流程合理化高危权限申请并掩护后台持久化驻留。
* **多源冗余托管与加密落盘架构**：为规避静态查杀，样本借助 GitHub、Cloudflare Pages 与自建域名分发经 AES 加密的分架构原生库（`libmine-arm32.so` / `libmine-arm64.so`），运行时在应用私有目录解密释放为可执行组件 `d-miner` 并通过代码动态组装矿池与加密传输参数启动。
* **状态感知规避机制**：通过高频检测设备锁屏与电源状态实现“亮屏休眠、息屏满载”的对抗策略，并将运行日志回传远端以监控挖矿状态。
* **端侧防御要点**：针对仿冒金融品牌且无正规商店来源的侧载 APK 实施安装拦截与签名核验；在行为层监控应用向私有目录写入可执行二进制并伴随息屏期异常多核 CPU 飙升、温升及矿池 TLS 外连的特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android Cryptojacker Disguised as Banking App Exploits Device Lock State - Seqrite](https://www.seqrite.com/blog/android-cryptojacker-disguised-as-banking-app-exploits-device-lock-state)
