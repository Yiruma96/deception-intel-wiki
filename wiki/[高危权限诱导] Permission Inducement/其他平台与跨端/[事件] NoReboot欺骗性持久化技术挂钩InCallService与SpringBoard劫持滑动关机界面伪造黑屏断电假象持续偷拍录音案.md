# [事件] NoReboot欺骗性持久化技术挂钩InCallService与SpringBoard劫持滑动关机界面伪造黑屏断电假象持续偷拍录音案

* **攻击类型**：移动端权限诱导与界面伪装持久化（iOS 假关机欺骗 PoC / 音视频后台持续采集）
* **活跃时间与地区**：2022-01（ZecOps 披露并公开 PoC，Malwarebytes 报道） · 全球 iOS 设备 · 定量指标：PoC 概念验证（未利用系统漏洞，Apple 无法通过单一漏洞补丁修复；原文未披露在野感染规模或涉案金额）
* **涉事软件与样本**：恶意技术/PoC 名称：`NoReboot`（ZecOps 研发）；被挂钩的系统守护进程：`InCallService`、`SpringBoard`、`Backboardd`（原文亦作 `BackBoardd`）；关联框架类与接口：`FBSSystemService`、`BKSDefaults`、`CFNotificationCenterGetDistributedCenter`；高危采集与通信能力：内置摄像头（camera）、内置麦克风（microphone）、持续蜂窝/Wi-Fi 网络连接；未披露 SHA-256/MD5 哈希或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：已驻留载荷挂钩三大系统守护进程

* **行为序列与强迫交互**：
  1. 已在目标 iOS 设备取得代码执行驻留点的 `NoReboot` 载荷，向负责关机信号转发的 `InCallService`、负责主屏 UI 交互的 `SpringBoard` 以及控制底层屏幕显示与按键输入的 `Backboardd` 注入挂钩逻辑，在不利用系统漏洞的前提下建立关机拦截能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：劫持“滑动来关机”系统信号

* **行为序列与强迫交互**：
  1. 受害者怀疑手机感染后，按常见安全排查习惯手动触发关机并拖动系统“滑动来关机”滑块，企图清空内存驻留木马。
  2. `InCallService` 原应通过 `FBSSystemService` 向 `SpringBoard` 发送真实关机信号，但挂钩代码拦截该信号并改道通知 `SpringBoard` 与 `Backboardd` 执行预设的假关机逻辑。
* **真实诱骗原话 / 界面文案**：

> **【被劫持的原生态关机确认界面文案】**
> * `"slide to power off"`（滑动来关机）

![阶段 2 实景（报告原图）：NoReboot 劫持 InCallService、SpringBoard 与 Backboardd 关机信号流示意图](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-f5828eb075_2651ad98.png)

#### 阶段 3：伪造黑屏停摆与隐藏加载动画

* **行为序列与强迫交互**：
  1. `SpringBoard` 执行注入逻辑后主动退出且不再自启，仅保留对长按按键的响应；由于负责交互响应的主进程停摆，设备在触控与外观上呈现完全“关机变砖”状态。
  2. `Backboardd` 同步执行隐藏处理，屏蔽 `SpringBoard` 退出时原本会显示的旋转加载圆圈动画（spinning wheel），消除屏幕异常提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Backboardd 隐藏旋转加载动画与监听开机回调核心片段](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-f5828eb075_7ad99cf6.png)

#### 阶段 4：黑屏持续窃密与假开机视觉闭环

* **行为序列与强迫交互**：
  1. 设备实际保持开机并维持实时网络连接，持续调用内置摄像头与麦克风窃取环境音视频，并可接收攻击者远程指令或外传敏感数据。
  2. 当受害者再次长按电源键试图“开机”时，接管屏幕控制的 `Backboardd` 渲染逼真的 Apple 启动 Logo 诱导用户松手（放弃触发真正的硬件强制重启），随后重新拉起 `SpringBoard` 并归还屏幕控制权，完成“已关机重启”的欺骗闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **三守护进程协同欺骗架构**：`NoReboot` 不依赖内核提权漏洞，而是通过挂钩 `InCallService` 切断 `FBSSystemService` 真实关机路径，利用 `SpringBoard` 退出制造无交互黑屏，并由 `Backboardd` 接管显示与按键状态机。
* **系统动画与启动标识伪造机制**：在 `Backboardd` 侧通过 `BKSDefaults` 接口抑制退出旋转动画与启动标识状态切换，并结合 `CFNotificationCenterGetDistributedCenter` 分布式通知回调同步监控假关机后的长按“开机”事件，利用人类对关机黑屏与 Apple Logo 的信任完成持久化伪装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [NoReboot Trojan Hijacks InCallService & SpringBoard Shutdown UI to Spy via Camera and Mic When Device Appears Off - Malwarebytes](https://www.malwarebytes.com/blog/news/2022/01/new-iphone-malware-spies-via-camera-when-device-appears-off)
