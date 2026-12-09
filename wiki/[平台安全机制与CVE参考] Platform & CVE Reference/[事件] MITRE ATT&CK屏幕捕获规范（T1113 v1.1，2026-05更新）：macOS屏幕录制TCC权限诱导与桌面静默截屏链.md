# [事件] MITRE ATT&CK 屏幕捕获规范（T1113 v1.1，2026-05 更新）：跨端与 macOS 桌面静默截屏机制

* **攻击类型**：数据收集（Collection）——屏幕捕获（Screen Capture）：利用远程访问模块、原生系统工具及图形捕获接口截取桌面画面
* **活跃时间与地区**：规范条目创建于 2017-05-31，于 2026-05-12 更新至版本 1.1 · 全球 Linux、Windows 与 macOS 企业终端环境 · 原规范未披露单一发案数、感染量或涉案金额
* **涉事软件与样本**：
  * **受滥用系统工具与接口**：原生截屏命令行工具（如 macOS `screencapture`、Linux `xwd` / `import`）及系统图形/媒体捕获接口（如 Apple Core Graphics 与 AVFoundation 框架、Windows GDI/GDI+ 及 `CopyFromScreen`）
  * **代表性关联家族与活动**：macOS 相关家族包括 `Cuckoo Stealer`、`Empire`、`FruitFly`、`LightSpy`、`MacMa`、`MacSpy`、`Proton`、`XAgentOSX`、`XCSSET`；跨平台与 Windows 家族包括 `BLUELIGHT`、`Catchamas`、`CHIMNEYSWEEP`、`Cobalt Strike`、`FinFisher`、`Flame`、`Micropsia`、`Pupy`、`ROKRAT`、`T9000`、`TajMahal`、`VOID MANTICORE` 等（原规范未披露样本哈希，无本地样本归档）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：后渗透载荷部署与截屏任务初始化

* **行为序列与强迫交互**：
  1. 攻击者在目标主机部署具备屏幕捕获能力的远程访问工具（RAT）或窃密载荷，在后渗透阶段初始化后台定时采集循环或注册截屏指令处理器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：周期性或事件触发式桌面画面捕获

* **行为序列与强迫交互**：
  1. 载荷直接调用系统原生截屏程序（如 macOS 上的 `screencapture`）或图形框架接口（如 Apple Core Graphics / AVFoundation、Windows 图形库），截取当前全屏、多显示器或活动窗口画面。
  2. 采集策略兼顾周期性与事件触发：部分样本按固定周期抓拍（如 `BLUELIGHT`、`Micropsia`、`XCSSET`），部分样本依据窗口标题关键词、特定应用运行、鼠标点击或活跃 Zoom 会议会话定向捕获（如 `Catchamas`、`Flame`、`Pupy`、`TajMahal`、`VOID MANTICORE`）；`FinFisher` 则在安装过程中将桌面截图置顶覆盖以遮挡系统提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：本地隐蔽缓存与编码封装

* **行为序列与强迫交互**：
  1. 截取的屏幕图像通常保存为 JPEG、PNG 或 BMP 文件并写入本地临时目录，部分样本采用编号命名或轻量单字节异或（XOR）编码封装（如 `T9000`、`XCSSET`、`Rover`、`SLOTHFULMEDIA`）等待外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：数据回传与防御监测边界

* **行为序列与强迫交互**：
  1. 载荷将暂存图像压缩加密后回传至 C2 服务器以提取屏幕上渲染的明文信息。由于该技术直接滥用系统合法功能，难以通过单纯的预防控制彻底阻断，防御重点在于监测可疑或非 GUI 父进程异常调用截屏工具与图形接口、写盘及后续图像外传行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Screen Capture, Technique T1113 - Enterprise | MITRE ATT&CK](https://attack.mitre.org/techniques/T1113)
