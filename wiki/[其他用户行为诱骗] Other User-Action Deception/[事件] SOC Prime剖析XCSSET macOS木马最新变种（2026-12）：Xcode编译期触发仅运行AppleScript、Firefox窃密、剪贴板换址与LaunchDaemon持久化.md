# [事件] SOC Prime剖析XCSSET macOS木马最新变种（2026-12）：Xcode编译期触发仅运行AppleScript、Firefox窃密、剪贴板换址与LaunchDaemon持久化

* **攻击类型**：macOS 开发者供应链木马 · 投毒 Xcode 工程触发仅运行 AppleScript、浏览器窃密、剪贴板劫持与持久化驻留
* **活跃时间与地区**：2026 年 11 月 27 日至 12 月 2 日披露（SOC Prime 援引 Microsoft Threat Intelligence / Microsoft Security Blog 分析） · 全球 macOS 软件开发者群体（原文未披露具体感染数量与涉案金额）
* **涉事软件与样本**：恶意家族 `XCSSET` 最新变种；载体为被感染的 Xcode 项目工程；核心仅运行（run-only）编译 AppleScript 模块 `vexyeqj`（窃密与剪贴板劫持）与 `xmyyeqjx`（LaunchDaemon 持久化）；集成修改版 `HackBrowserData` 工具；关联分发端点特征 `WebsiteHook` 及临时/宿主目录 `/tmp`、`~/`（原文未披露具体样本哈希与完整域名）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：供应链投毒与开发工程引入

* **行为序列与强迫交互**：
  1. 攻击者感染并篡改共享 Xcode 项目工程文件，借助代码仓库或开发者协作流程向目标 macOS 开发者传播。
  2. 开发者在本地下载并打开来源不可信的 Xcode 工程后，在常规构建与开发工作流中进入四阶段感染链起点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：编译期静默触发仅运行 AppleScript

* **行为序列与强迫交互**：
  1. 受害者使用 Xcode 打开并构建被投毒项目时，恶意构建流程自动触发，依托仅运行（run-only）编译形态的 AppleScript 在终端上下文静默执行。
  2. 恶意脚本在 `/tmp` 及用户主目录 `~/` 下释放并解码后续阶段模块，借助原生脚本解释环境隐藏真实逻辑，绕过针对明文源码的人工审查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：模块化浏览器窃密与剪贴板加密地址劫持

* **行为序列与强迫交互**：
  1. 窃密模块 `vexyeqj` 加载修改版开源工具 `HackBrowserData`，新增针对 Firefox 浏览器的凭据与敏感信息采集能力。
  2. 木马持续监控系统剪贴板内容，一旦识别到受害者复制加密货币钱包地址，即实施剪贴板劫持并篡改为攻击者地址以窃取数字资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：LaunchDaemons 持久化与系统更新偏好篡改

* **行为序列与强迫交互**：
  1. 持久化模块 `xmyyeqjx` 写入未经授权的 `LaunchDaemons` 配置文件（plist），建立跨重启的深层驻留机制。
  2. 攻击链同时对 macOS 软件更新偏好设置（Software Update preferences）实施未授权修改，维持长期隐蔽存活并支持继续向其他本地 Xcode 工程传播。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心战术归类**：涵盖供应链初始访问（Initial Access）、隐藏脚本执行与持久化（Execution / Persistence）以及凭据与金融资产窃取（Collection / Impact）。
* **仅运行 AppleScript 对抗逆向**：核心功能封装为仅运行（run-only）编译态 AppleScript，并拆分为 `vexyeqj` 与 `xmyyeqjx` 两个独立职责模块；结合编码解码与开发目录上下文调度，提升静态分析与人工审计难度。
* **功能扩展特征**：相比早期版本，新变种引入魔改 `HackBrowserData` 补齐 Firefox 窃密面，叠加剪贴板加密货币地址劫持、LaunchDaemon 驻留及系统更新偏好篡改，形成面向 macOS 开发者生态的长期窃密与横向扩散体系。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [XCSSET Malware Evolves With New macOS Capabilities - SOC Prime](https://socprime.com/active-threats/xcsset-malware-evolves-with-new-modules-and-techniques)
