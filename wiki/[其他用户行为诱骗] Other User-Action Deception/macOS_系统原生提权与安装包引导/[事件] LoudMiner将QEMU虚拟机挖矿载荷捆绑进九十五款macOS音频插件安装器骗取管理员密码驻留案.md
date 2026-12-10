# [事件] LoudMiner将QEMU虚拟机挖矿载荷捆绑进九十五款macOS音频插件安装器骗取管理员密码驻留案

* **攻击类型**：高危权限诱导（盗版专业软件安装器提权与隐藏虚拟化挖矿驻留）
* **活跃时间与地区**：2018年8月（首款 Windows 样本与分发域名注册于 2018-08-24）至 2019年6月披露 · 全球（报告援引多起 Apple 官方论坛及俄语技术社区受害用户求助记录）· 共监测到 137 款被木马化的盗版 VST 音频软件（macOS 端 95 款、Windows 端 42 款），由单一 WordPress 站点串联 29 台外部服务器分发；macOS 端可并发运行 2 个 Linux 虚拟机实例（每实例默认 1 核 CPU、128 MB 内存），Windows 端配置为 2 核 CPU（上限 90%）与 1 GB 内存。
* **涉事软件与样本**：
  * **伪装载体**：Propellerhead Reason、Ableton Live（如 `Ableton.Live.Suite.10.0.6.Multilingual.x64.WIN.zip`）、Sylenth1（`Lennar_Digital_Sylenth1_2.2.1.dmg`）、Nexus、Reaktor 6、AutoTune、Kontakt Native Instruments 5.7、Virtual DJ 8 Pro Infinity（`Virtual_DJ_8_Pro_Infinity_macOS.pkg`）、Native Instruments Massive（`Massive_v1.5.5_Installer_macOS.dmg`）、`Polyverse.Music.Manipulator.v1.0.1.macOS.dmg`、`Spectrasonics_Omnisphere_2.5_OSx.dmg`、`Sonic_Academy_ANA_2.0.3_x86_64.msi` 等。
  * **恶意家族与载荷**：`OSX/LoudMiner.A`（v1）、`OSX/LoudMiner.B`（v2）、`OSX/LoudMiner.C`（v3）、`Win32/LoudMiner.A`（v4）；内嵌 QEMU（macOS）或 VirtualBox 与 `VBoxVmService`（Windows），运行 Tiny Core Linux 9.0 镜像并执行门罗币矿机 XMRig。
  * **涉事域名**：分发站点 `vstcrack[.]com` 及外部托管域 `d-d[.]host`、`d-d[.]live`、`d-d[.]space`、`m-m[.]icu`；更新节点 `aly001[.]hopto.org`、`system-update[.]is`；矿池域名 `system-update[.]info`、`system-check[.]services`。
  * **高危权限**：macOS 安装向导管理员密码提权（写入系统级守护进程并调整可执行权限）；Windows 端 MSI 安装提权及 Oracle VirtualBox 网络驱动信任确认弹窗。
  * **代表性样本哈希（SHA-1）**：`71030028c4e1b844c85138bd77ddea96a190ec2c`（macOS v1）、`7dc9f8ca07cd8e0247cf15cd8d2da2190a02fc90`（macOS v2）、`88efc767a32299e922f141f82c8d584585e2161`（macOS v3）、`23faacfc23cfef65504d7fa20854030b96a9df91`（Windows v4）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. 攻击者搭建面向音乐制作人的盗版 VST 软件站点 `vstcrack[.]com`，针对算力充沛且文件体积普遍庞大的音频宿主与合成器（如 Ableton Live、Omnisphere、Massive）提供“破解版”下载入口，并由站点管理员在评论区配合引导。
  2. 点击下载后，安装包并非托管于主站，而是跳转至 29 台外部 HTTP 主机拉取体积庞大的磁盘映像（`.dmg`）、安装器包（`.pkg`）或压缩包（`.zip`/`.rar`/`.msi`），以正常软件庞大的资源体积掩护内嵌的 Linux 虚拟机镜像。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导进入与下载/安装

* **行为序列与强迫交互**：
  1. 受害者挂载下载的磁盘映像或解压安装包，并按随附的安装指引（setup instructions）逐步执行安装流程。
  2. macOS 端引导用户双击主安装器并输入系统管理员密码放行；Windows 端则通过 MSI 安装包拉起静默 VirtualBox 部署流程，期间会触发第三方驱动（Oracle 网络适配器）的信任确认弹窗，诱导用户为获取破解软件而点击信任放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内提权与持久化驻留

* **行为序列与强迫交互**：
  1. 获得安装权限后，安装器**先部署挖矿虚拟化载荷、再释放可用的盗版 VST 音频软件**，确保音乐插件正常可用以降低受害者警觉，同时在安装末尾清除临时安装文件。
  2. macOS 端在系统目录创建隐藏子目录或随机命名目录，写入带自启与保活属性的系统级守护进程配置，开机即无界面（headless）挂载 Tiny Core Linux 镜像；Windows 端将 VirtualBox 与虚拟机镜像目录设为隐藏属性，并注册系统服务实现开机自启。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：隐蔽挖矿与远程更新收割

* **行为序列与强迫交互**：
  1. 虚拟机启动后在后台运行 XMRig 连接外部矿池进行门罗币挖矿；部分受害用户（如 Apple 社区用户“Macloni”）发现根权限进程异常占用高额 CPU 甚至被迫重装系统。
  2. macOS 端内置资源监控脚本动态检测主机状态：一旦检测到用户打开“活动监视器”（Activity Monitor），立即卸载挖矿守护进程；同时根据系统空闲时长与全核 CPU 利用率（超过阈值 85% 时停机）启停任务以规避排查。
  3. 虚拟机内部定期通过加密传输协议向控制端拉取新版矿池配置与挖矿组件，并上报本机 IP 与日期标识以统计收益。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨版本混淆与载荷掩护架构**：
  * **macOS 演进（v1–v3）**：v1 直接将 QEMU 二进制、两份 `.qcow2` 镜像与多组固定命名守护进程明文落地；v2 改用前置安装器先清理旧版载荷，再基于随机命名模板动态生成二进制、目录与守护项名称，并通过检测硬件加速标志防止重复安装；v3 进一步将载荷封装进加密磁盘映像并剥离脚本注释、实施代码混淆。
  * **Windows 封装（v4）**：利用 `BAT2EXE` 将初始化逻辑封装为二进制并隐藏关键目录，借助 `VBoxVmService` 将虚拟机转为标准系统服务持续运行。
* **高层次战术特征与端侧缓解**：
  * 核心行为覆盖执行（Execution）、持久化（Persistence）与防御规避（Defense Evasion）三大战术阶段。
  * **检测与缓解要点**：在终端侧审计第三方安装包提权后的子进程与守护项注册行为；对未声明虚拟化用途的音频/工具软件私自释放 QEMU/VirtualBox 运行时、无界面启动虚拟化加速以及访问异常矿池与远程更新域名的行为实施阻断与告警。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [LoudMiner: Cross-platform mining in cracked VST software](https://www.welivesecurity.com/2019/06/20/loudminer-mining-cracked-vst-software)
