# [事件] Broadcom赛门铁克通报Hagaseca THost9多阶段安卓远控（2026-09）：滥用无障碍自动化、暴露ADB与Redroid容器接管链

* **攻击类型**：Android 多阶段远控加载器与高危权限滥用（利用暴露 ADB 端口与 Redroid 容器环境投递、专用加壳隐藏逻辑、前台服务驻留、滥用无障碍服务自动化交互并解包二阶段全能 RAT）
* **活跃时间与地区**：2026 年 9 月 16 日（Broadcom Symantec 发布防护通告）· 全球范围（针对暴露在公网的 Android 调试桥 ADB 端口设备及容器化 Redroid 云手机环境）· 原文未披露具体感染数量与涉案金额
* **涉事软件与样本**：
  * **恶意家族与载荷**：`Hagaseca` 恶意软件集群；代表性多阶段远控加载器样本构建版 `THost9` APK（包含专用加壳器与启动器及二阶段多功能 RAT）
  * **研究追踪方与厂商检出名**：Dark Atlas 研究团队报告；Broadcom Symantec 移动端检出名 `AdLibrary:Generisk`、`Android.Reputation.2`、`AppRisk:Generisk`，网络侧关联域名与 IP 已纳入 WebPulse 安全分类拦截
  * **滥用接口与权限**：互联网暴露的 Android Debug Bridge（ADB）端口、Redroid 容器化环境、前台服务（Foreground Services）、Android 无障碍设置（Accessibility Settings）
  * **哈希与具体包名**：原文未披露具体包名、域名/IP 列表或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：扫描暴露 ADB 与 Redroid 容器入口并投递加壳加载器

* **行为序列与强迫交互**：
  1. 攻击者所属的 `Hagaseca` 恶意集群瞄准存在风险的 Android 系统，专门扫描并利用暴露在互联网上的 Android Debug Bridge（ADB）端口以及容器化的 Redroid（Remote Android）环境。
  2. 通过上述暴露调试入口向目标终端或容器实例投递高度定制的专用加壳器（packer）与启动器（launcher），以 `THost9` APK 构建版为典型代表。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：规避检测、前台服务保活与滥用无障碍设置自动化交互

* **行为序列与强迫交互**：
  1. `THost9` 首阶段加载器组件通过隐藏核心恶意逻辑来实施检测规避。
  2. 利用 Android 前台服务（foreground services）维持进程持久化驻留，防止被系统后台清理机制回收。
  3. 滥用 Android 无障碍设置（Accessibility Settings），借助辅助功能接口自动化执行设备端侧交互与控制动作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：解包并执行二阶段多功能远控木马（RAT）

* **行为序列与强迫交互**：
  1. 一旦首阶段载荷在受害设备或 Redroid 容器上激活并建立稳定运行状态，主安装包随即在运行时解包并执行隐藏的第二阶段载荷。
  2. 该二阶段载荷作为一个多功能远程访问木马（RAT）运行，向攻击者授予对目标 Android 系统的完全管理控制权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远程控制、数据外传与动态扩展模块化攻击

* **行为序列与强迫交互**：
  1. 攻击者借助二阶段 RAT 实施全面后渗透操作，包括远程命令执行（remote command execution）与设备端敏感数据窃取外传（data exfiltration）。
  2. 恶意载荷还可将受控终端或 Redroid 云手机节点用作网络隧道代理（network tunneling），并按需向设备动态下载安装额外功能模块（dynamic module installation）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hagaseca THost9 - a multi-stage Android RAT Loader - Broadcom Symantec](https://www.broadcom.com/support/security-center/protection-bulletin/hagaseca-thost9-a-multi-stage-android-rat-loader)
